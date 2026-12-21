import csv
from pathlib import Path

data = Path(__file__).resolve().parent / "data"

def read(name):
    with (data / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))

districts = read("pakistan_accidents_district_punjab.csv")
annual = read("pakistan_road_accidents_2006_2023.csv")
print(len(districts), "district rows and", len(annual), "accident summary rows")
print("Annual reporting types:", sorted({r["Year_Type"] for r in annual}))
assert len({r["District"] for r in districts}) == len(districts)
rows = []
for r in districts:
    calls = int(r["Emergency_Calls"])
    assert calls > 0
    rows.append([r["District"], calls, round(100*int(r["Road_Accidents"])/calls, 2),
                 round(100*int(r["Medical"])/calls, 2)])
rows.sort(key=lambda row: -row[1])
with (data.parent / "district_summary.csv").open("w", newline="") as out:
    writer = csv.writer(out)
    writer.writerow(["District", "Emergency calls", "Road %", "Medical %"])
    writer.writerows(rows)
for district, calls, road, medical in rows:
    if district == "Narowal":
        print(f"{district}: {calls:,} cumulative emergency calls, {road}% road, {medical}% medical")
