# Narowal | Rescue 1122 emergency demand

A Python study of how Narowal's emergency call mix compares with other districts in Punjab, Pakistan. The public data contain cumulative counts. Measuring ambulance response requires separate incident timestamps.

## Run

With Python 3.10+, run `python3 analyze.py` or press **Ctrl+Shift+B** in VS Code. The first run fetches two checksum-verified files into `data/`. Subsequent runs work offline. The script writes `district_summary.csv`. Ubuntu users can run `bash start.sh` to check the computer and launch VS Code.

[Data audit](reports/audit.md) · [Two-hour plan](docs/PLAN.md) · [Work log](docs/LOG.md) · [Data source](https://huggingface.co/datasets/jason1966/ahsanneural_pakistan-traffic-accidents-ntrc-and-pbs)

## District comparison

K-means identified two broad groups across 37 districts. The closest emergency mix to Narowal was Jhelum (spelled Jehlum in the source). See the [scores, sensitivity check and membership](reports/groups.md). Similar mixes do not establish similar travel times.

## Response times

Use [the local measurement guide](docs/RESPONSE.md) for approved event timestamps. It covers call-to-arrival, dispatch delays, exclusions and reporting safeguards. No real incident data are bundled.
