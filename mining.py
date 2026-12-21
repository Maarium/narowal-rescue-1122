"""Small, deterministic K-means implementation for the 37 district profiles."""
from collections import Counter
from dataclasses import dataclass
from math import dist, sqrt
from random import Random
from statistics import fmean

from sources import TYPES, counts


@dataclass
class Fit:
    groups: tuple
    inertia: float
    score: float

    @property
    def sizes(self):
        return sorted(Counter(self.groups).values())


def shares(row):
    return tuple(v / int(row["Emergency_Calls"]) for v in counts(row, TYPES))


def silhouette(points, groups):
    """Mean of (b-a)/max(a,b), assigning zero to singleton groups."""
    values = []
    for i, point in enumerate(points):
        by_group = {}
        for j, other in enumerate(points):
            if i != j:
                by_group.setdefault(groups[j], []).append(dist(point, other))
        own = by_group.pop(groups[i], [])
        if not own or not by_group:
            values.append(0.0)
            continue
        a = fmean(own)
        b = min(map(fmean, by_group.values()))
        values.append((b - a) / max(a, b) if max(a, b) else 0)
    return fmean(values)


def kmeans(points, k, starts=200, seed=1122):
    if not 2 <= k < len(points) or len(set(points)) < k:
        raise ValueError("Insufficient distinct profiles")
    rng = Random(seed)
    best_loss, best = float("inf"), None
    for _ in range(starts):
        centers = [rng.choice(points)]
        while len(centers) < k:
            weights = [min(dist(p, c) ** 2 for c in centers) for p in points]
            centers.extend(rng.choices(points, weights=weights))
        previous = None
        for _ in range(100):
            labels = tuple(min(range(k), key=lambda j: dist(p, centers[j])) for p in points)
            if labels == previous:
                loss = sum(dist(p, centers[j]) ** 2 for p, j in zip(points, labels))
                if loss < best_loss:
                    best_loss, best = loss, labels
                break
            if len(set(labels)) < k:
                break  # Discard a start if a group lost all its members.
            previous = labels
            centers = []
            for j in range(k):
                members = [p for p, label in zip(points, labels) if label == j]
                centers.append(tuple(map(fmean, zip(*members))))
    if best is None:
        raise ValueError("No converged partition")
    return Fit(best, best_loss, silhouette(points, best))


def study(rows):
    names = [r["District"] for r in rows]
    target = names.index("Narowal")
    raw = [shares(row) for row in rows]
    points = [tuple(map(sqrt, p)) for p in raw]
    candidates = {k: kmeans(points, k) for k in range(2, 6)}
    k = max(candidates, key=lambda n: candidates[n].score)
    labels = candidates[k].groups
    # Number groups by increasing mean road share, independent of initialization order.
    ordered = sorted(set(labels), key=lambda g: fmean(
        p[0] for p, j in zip(raw, labels) if j == g))
    groups = {name: ordered.index(j) + 1 for name, j in zip(names, labels)}
    peers = sorted((dist(p, points[target]) / sqrt(2), name)
                   for name, p in zip(names, points) if name != "Narowal")
    alternate = kmeans(raw, k).groups
    changed = [name for i, name in enumerate(names)
               if (labels[i] == labels[target]) != (alternate[i] == alternate[target])]
    return candidates, k, groups, peers, changed


def write_models(path, rows, result):
    candidates, k, groups, peers, changed = result
    lines = [
        "# District profiles", "",
        "Each district has equal weight. Divide the seven emergency categories by total emergency calls, then take square roots. This makes Euclidean distance proportional to Hellinger distance and reduces the influence of common categories. Size, name and location are excluded.", "",
        "For each k, keep the lowest within-group sum of squares across 200 seeded K-means++ starts (seed 1122). Select the highest mean silhouette, which measures separation on these same districts. Values near zero indicate overlapping groups.", "",
        "| Groups | Sizes, smallest first | Sum of squares | Mean silhouette |",
        "| ---: | --- | ---: | ---: |",
    ]
    for n, fit in candidates.items():
        lines.append(f"| {n} | {', '.join(map(str, fit.sizes))} | {fit.inertia:.5f} | {fit.score:.3f} |")
    lines += ["", f"Selected **{k} groups**. Group numbers increase with the average road accident share. Narowal belongs to group {groups['Narowal']}.", "",
              "| Group | Districts | Mean medical share | Mean road share |",
              "| ---: | ---: | ---: | ---: |"]
    for j in range(1, k + 1):
        members = [shares(r) for r in rows if groups[r["District"]] == j]
        lines.append(f"| {j} | {len(members)} | {fmean(p[1] for p in members):.2%} | {fmean(p[0] for p in members):.2%} |")
    lines += ["", "## Nearest profiles to Narowal", "",
              "Hellinger distance ranges from 0 (identical shares) to 1 (no overlap). A district near a group boundary can be close to a member of another group. These are statistical comparisons, not geographic distances.", "",
              "| District as reported | Distance | Group |", "| --- | ---: | ---: |"]
    for distance, name in peers[:5]:
        lines.append(f"| {name} | {distance:.4f} | {groups[name]} |")
    lines += ["", "## Sensitivity", "",
              f"Using raw shares instead of square roots changed group membership relative to Narowal for **{len(changed)} of {len(rows)-1}** other districts. Treat the grouping as exploratory. Reporting differences can also affect similarity.",
              "", "## Group membership", ""]
    for j in range(1, k + 1):
        lines.append(f"- **{j}** — " + ", ".join(n for n, g in groups.items() if g == j))
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
