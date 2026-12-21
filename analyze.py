"""Build the Narowal emergency demand study from verified inputs."""
import csv
from findings import write_findings
from mining import study, write_models
from sources import ROOT, load, write_audit


def main(root=ROOT):
    districts, issues, trend = load(root)
    reports = root / "reports"
    reports.mkdir(exist_ok=True)
    write_audit(reports / "audit.md", issues, trend)
    print(f"{len(districts)} districts checked. {len(issues)} inconsistent annual rows excluded.")
    result = study(districts)
    write_models(reports / "groups.md", districts, result)
    write_findings(reports, districts, trend, result)
    candidates, k, groups, peers, _ = result
    print(f"{k} groups, silhouette {candidates[k].score:.3f}. Closest profile: {peers[0][1]}.")
    with (root / "district_summary.csv").open("w", newline="", encoding="utf-8") as out:
        writer = csv.writer(out)
        writer.writerow(["District", "Emergency calls", "Road %", "Medical %", "Group"])
        for row in sorted(districts, key=lambda r: -int(r["Emergency_Calls"])):
            calls = int(row["Emergency_Calls"])
            road = int(row["Road_Accidents"]) * 100 / calls
            medical = int(row["Medical"]) * 100 / calls
            writer.writerow([row["District"], calls, f"{road:.2f}", f"{medical:.2f}", groups[row["District"]]])
            if row["District"] == "Narowal":
                print(f"Narowal: {calls:,} cumulative emergencies, {road:.2f}% road, {medical:.2f}% medical.")


if __name__ == "__main__":
    main()
