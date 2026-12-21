"""Retrieve and validate the two public tables. Never overwrite a changed file."""
import csv
import hashlib
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
BASE = "https://huggingface.co/datasets/jason1966/ahsanneural_pakistan-traffic-accidents-ntrc-and-pbs"
REV = "87c938c8307f8c3300dcaa28a7d102c2a2516013"
DISTRICT = "pakistan_accidents_district_punjab.csv"
ANNUAL = "pakistan_road_accidents_2006_2023.csv"
HASHES = {
    DISTRICT: "d71a7ee2d5b1a834f319c01da34c0c903dd5d08d7db6c834bd5280dec2ec4b53",
    ANNUAL: "a0cae819eea2c62c0d7e4d1bb2e0079ca011cf73ae32a2ca7745645da00c7cff",
}
TYPES = ("Road_Accidents", "Medical", "Fire", "Structure_Collapse",
         "Crime_Incidents", "Drowning", "Misc")


def fetch(folder):
    folder.mkdir(parents=True, exist_ok=True)
    for name, expected in HASHES.items():
        path = folder / name
        if path.exists():
            data = path.read_bytes()
        else:
            with urlopen(f"{BASE}/resolve/{REV}/{name}", timeout=30) as response:
                data = response.read(1_000_000)
        if hashlib.sha256(data).hexdigest() != expected:
            raise ValueError(f"{name} differs from the pinned source. Check your copy.")
        if not path.exists():
            with path.open("xb") as dest:
                dest.write(data)


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as source:
        return list(csv.DictReader(source))


def counts(row, keys):
    values = [int(row[k]) for k in keys]
    if min(values) < 0:
        raise ValueError("Negative count")
    return values


def validate(districts, annual):
    names, periods, issues, trend = set(), set(), [], []
    for row in districts:
        name = row["District"].strip().casefold()
        if not name or name in names or row["Province"] != "Punjab":
            raise ValueError("Missing, duplicate or non-Punjab district")
        names.add(name)
        total = int(row["Emergency_Calls"])
        if total <= 0 or sum(counts(row, TYPES)) != total:
            raise ValueError(f"Invalid category total for {name}")
    if "narowal" not in names:
        raise ValueError("Narowal missing")
    for row in annual:
        key = tuple(row[k].strip() for k in ("Province", "Year_Type", "Year"))
        if not all(key) or key in periods:
            raise ValueError("Missing or duplicate period key")
        periods.add(key)
        total, fatal, other = counts(row, ("Total_Accidents", "Fatal_Accidents",
                                          "Non_Fatal_Accidents"))
        if total != fatal + other:
            issues.append((*key, total, fatal + other))
        elif key[:2] == ("Punjab", "Fiscal"):
            trend.append((key[2], total))
    return issues, sorted(trend)


def load(root=ROOT):
    folder = root / "data"
    fetch(folder)
    districts, annual = read(folder / DISTRICT), read(folder / ANNUAL)
    issues, trend = validate(districts, annual)
    if (len(districts), len(annual), len(trend)) != (37, 79, 13):
        raise ValueError("Unexpected snapshot coverage")
    return sorted(districts, key=lambda r: r["District"]), issues, trend


def write_audit(path, issues, trend):
    lines = [
        "# Source checks", "",
        f"[Pinned mirror]({BASE}/tree/{REV}) · [Kaggle source](https://www.kaggle.com/datasets/ahsanneural/pakistan-traffic-accidents-ntrc-and-pbs)",
        "", "Both raw files are verified by SHA-256 before use. The mirror lists the license as unknown. Raw data stay local.", "",
        "## District emergency counts", "",
        "All 37 Punjab district names are unique. Each positive emergency total equals the sum of seven nonnegative category counts. The mirror attributes these cumulative counts to Rescue 1122. A common reporting window is unverified.", "",
        "## Annual road accident counts", "",
        f"79 unique area, period type and year combinations. {len(issues)} rows failed reconciliation and were excluded without editing their source values.", "",
        "| Area | Period | Year | Reported total | Fatal + nonfatal |",
        "| --- | --- | --- | ---: | ---: |",
    ]
    lines += ["| " + " | ".join(map(str, issue)) + " |" for issue in issues]
    lines += ["", f"The separate Punjab series uses {len(trend)} fiscal years from {trend[0][0]} to {trend[-1][0]}. No national or calendar rows enter it. It is never joined to district counts.", "", "## File digests", ""]
    lines += [f"- `{k}` — `{v}`" for k, v in HASHES.items()]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
