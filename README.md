# Narowal | Rescue 1122 emergency demand

A Python study of how Narowal's emergency call mix compares with other districts in Punjab, Pakistan. The public data contain cumulative counts. Measuring ambulance response requires separate incident timestamps.

## Run

With Python 3.10+, run `python3 analyze.py` or press **Ctrl+Shift+B** in VS Code. The first run fetches two checksum-verified files into `data/`. Subsequent runs work offline. The script writes `district_summary.csv`. Ubuntu users can run `bash start.sh` to check the computer and launch VS Code.

[Data audit](reports/audit.md) · [Two-hour plan](docs/PLAN.md) · [Work log](docs/LOG.md) · [Data source](https://huggingface.co/datasets/jason1966/ahsanneural_pakistan-traffic-accidents-ntrc-and-pbs)
