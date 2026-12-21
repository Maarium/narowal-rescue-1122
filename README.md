# Rescue 1122 | Narowal emergency demand

Which Punjab districts have an emergency call mix similar to Narowal’s, and where should an ambulance response audit begin?

Medical emergencies and road accidents represent **159,202 of 193,261 recorded emergencies (82.38%)** in Narowal. Jhelum and Chakwal have the closest category profiles among the other 36 districts. The data are cumulative and contain no ambulance arrival times. They cannot show which station is slow or how many minutes a move would save.

![Narowal emergency mix and the separate Punjab accident trend](reports/comparison.svg)

[Findings](reports/findings.md) · [Clustering](reports/groups.md) · [Source audit](reports/audit.md)

## Run the study

Use Python 3.10+ from the project root. No additional packages are required.

```bash
python3 analyze.py
python3 -m unittest discover -s tests
```

The first run downloads two public CSVs and verifies their SHA-256 digests. Later runs use the local cache. The analysis rebuilds `reports/` and writes `district_summary.csv` locally. In VS Code, **Ctrl+Shift+B** runs the analysis. On Ubuntu, `bash start.sh` also checks the machine and opens VS Code if installed.

## Method and limits

K-means compares seven emergency shares per district. Of four candidate partitions, two groups had the highest mean silhouette (0.409). Interpret them as exploratory comparisons. The separate Punjab trend uses 13 fiscal years and excludes national and calendar-year totals.

The [source mirror](https://huggingface.co/datasets/jason1966/ahsanneural_pakistan-traffic-accidents-ntrc-and-pbs) lists an unknown license. Raw tables, maps, machine reports and private records stay out of Git. Run the [response-time analysis](docs/RESPONSE.md) only on authorized local data.

[Ubuntu and VS Code](docs/SETUP.md) · [Two-hour plan](docs/PLAN.md) · [Work log](docs/LOG.md)
