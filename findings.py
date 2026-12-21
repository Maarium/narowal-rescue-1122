"""Generate a GitHub-readable figure and a short analytic brief."""
from statistics import median
from xml.sax.saxutils import escape

from mining import shares
from sources import TYPES

LABELS = ("Road accidents", "Medical", "Fire", "Structure collapse",
          "Crime incidents", "Drowning", "Miscellaneous")
INK, MUTED, TEAL, BLUE = "#112d40", "#465e70", "#007567", "#325eba"


def comparison(districts):
    target = next(row for row in districts if row["District"] == "Narowal")
    medians = map(median, zip(*(shares(r) for r in districts)))
    rows = [(label, int(target[key]), local, reference, 100 * (local - reference))
            for label, key, local, reference in zip(LABELS, TYPES, shares(target), medians)]
    return sorted(rows, key=lambda row: -row[1])


def figure(table, trend):
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="760" viewBox="0 0 1000 760" role="img">',
           '<title>Narowal emergency shares and the separate Punjab accident series</title>',
           '<desc>Each call category is compared with its median share across 37 districts. The lower line shows annual Punjab road accident totals.</desc>',
           '<rect width="1000" height="760" fill="#ffffff"/>',
           '<g font-family="DejaVu Sans, sans-serif">']

    def text(x, y, value, size=16, color=INK, bold=False, anchor="start"):
        weight = "bold" if bold else "normal"
        svg.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(value))}</text>')

    def line(x1, y1, x2, y2, color="#d6e3ea"):
        svg.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}"/>')

    text(36, 42, "Narowal’s emergency call mix", 29, bold=True)
    text(36, 73, "Cumulative emergency calls by type, compared with the median share across 37 Punjab districts.", 16, MUTED)
    text(36, 119, "Emergency type", 15, MUTED, True)
    for x, label in [(314, "Calls"), (442, "Narowal"), (552, "Median")]:
        text(x, 119, label, 15, MUTED, True, "end")
    text(594, 119, "Gap in percentage points", 15, MUTED, True)
    line(36, 132, 964, 132)
    zero = 727
    for i, (label, count, share, ref, gap) in enumerate(table):
        y = 160 + i * 40
        text(36, y, label)
        for x, value in [(314, f"{count:,}"), (442, f"{share:.2%}"), (552, f"{ref:.2%}")]:
            text(x, y, value, 16, INK, x == 442, "end")
        end = zero + gap * 60
        color = TEAL if gap > 0 else BLUE if gap < 0 else MUTED
        if gap:
            svg.append(f'<rect x="{min(end,zero):.2f}" y="{y-14}" width="{abs(end-zero):.2f}" height="15" fill="{color}"/>')
        text(964, y, f"{gap:+.2f}" if gap else "0.00", 16, color, True, "end")
    line(zero, 137, zero, 411, "#889ead")
    line(36, 433, 964, 433)
    text(36, 478, "Road accidents across Punjab", 25, bold=True)
    text(36, 506, "Separate provincial series by fiscal year. Counts cover all of Punjab.", 16, MUTED)
    for tick in (3000, 4000, 5000):
        y = 685 - (tick - 3000) * 0.05
        line(111, y, 941, y)
        text(94, y + 5, f"{tick:,}", 14, MUTED, anchor="end")
    coords = [(112 + 828*i/(len(trend)-1), 685 - (v-3000)*0.05) for i, (_, v) in enumerate(trend)]
    points = " ".join(f"{x:.1f},{y:.1f}" for x, y in coords)
    svg.append(f'<polyline points="{points}" stroke="{TEAL}" fill="none" stroke-width="3" stroke-linejoin="round"/>')
    lowest = min(range(len(trend)), key=lambda i: trend[i][1])
    for i, ((year, v), (x, y)) in enumerate(zip(trend, coords)):
        svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{TEAL}"/>')
        if i in (0, lowest, len(trend) - 1):
            text(x, y-13, f"{v:,}", 15, TEAL, True, "middle")
        if i % 2 == 0:
            text(x, 716, year, 14, MUTED, anchor="middle")
    text(36, 746, "Sources   /   Rescue 1122 and Pakistan Bureau of Statistics via the pinned Kaggle mirror", 13, MUTED)
    return "\n".join(svg + ["</g></svg>", ""])


def write_findings(folder, districts, trend, result):
    table = comparison(districts)
    folder.joinpath("comparison.svg").write_text(figure(table, trend), encoding="utf-8")
    total = sum(row[1] for row in table)
    combined = sum(row[1] for row in table[:2])
    gap = max(table, key=lambda r: abs(r[-1]))
    _, k, _, peers, _ = result
    first, last = trend[0], trend[-1]
    low = min(trend, key=lambda pair: pair[1])
    lines = [
        "# Narowal emergency demand", "",
        f"Medical calls and road accidents together account for **{combined:,} of {total:,} emergencies ({combined/total:.2%})**. Start the response audit with these two categories, retaining all other calls as a comparison group. High volume alone does not identify slow responses.", "",
        "![Emergency shares and the Punjab fiscal-year road accident series](comparison.svg)", "",
        "## Where Narowal differs", "",
        f"The largest absolute gap is in **{gap[0].lower()}** calls ({gap[-1]:+.2f} percentage points). Review how dispatchers classify these calls before interpreting the gap as a local service need.", "",
        "| Category | Narowal calls | Share | Median district share | Difference (pp) |",
        "| --- | ---: | ---: | ---: | ---: |",
    ]
    for name, count, share, ref, delta in table:
        lines.append(f"| {name} | {count:,} | {share:.2%} | {ref:.2%} | {delta:+.2f} |")
    lines += [
        "", "Each median includes Narowal and gives every district equal weight. Column medians are computed independently and need not sum to 100%. Differences use unrounded shares.", "",
        f"K-means selected {k} groups. The nearest profiles by category share are {peers[0][1]} and {peers[1][1]} (source spellings). Compare coding practices with these districts first. Their geography and fleet capacity may differ. [Model details](groups.md)", "",
        "## Provincial context", "",
        f"Punjab recorded {first[1]:,} road accidents in {first[0]}, a series low of {low[1]:,} in {low[0]}, and {last[1]:,} in {last[0]}. The last count is {abs(last[1]/first[1]-1):.1%} below the first. These provincial totals cannot establish a trend for Narowal.", "",
        "## Decision", "",
        "Keep current staging recommendations open until actual call, dispatch and arrival times can be linked to vehicle availability. The two public files cannot identify a slow shift, locate a street hotspot or establish minutes saved.", "",
        "[Source audit](audit.md) · [Response measurement protocol](../docs/RESPONSE.md)",
    ]
    folder.joinpath("findings.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
