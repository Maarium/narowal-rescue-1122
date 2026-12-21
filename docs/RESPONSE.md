# Measuring ambulance response in Narowal

No incident records were included in the public sources. This module runs separately on an approved local extract. Its tests use artificial timestamps only.

## Prepare the extract

Request at least 12 months of Narowal ambulance calls, with one row per incident and the first ambulance arrival. Pair that arrival with the dispatch of the same unit. Require the same definitions across shifts. Ask the data custodian for a separate breakdown of cancellations, unanswered calls and missing logs.

Use a random study key. Exclude names, phone numbers, addresses, patient notes, exact coordinates and operational identifiers. Work only on an approved machine. Keep the file in the ignored `private/` folder and out of chat and Git. Timestamped records can remain sensitive even without names.

Required CSV header, in order

```csv
event_key,call_at,dispatch_at,arrival_at
```

Use ISO 8601 dates and times with offsets such as `2025-01-01T09:30:00+05:00`. Keep missing values blank. Run from the repository root.

```bash
python3 response.py private/incidents.csv
```

## Interpret the output

- All rows sharing a repeated key are excluded to avoid choosing an arbitrary record. The JSON reports one exclusion reason per rejected row. Check coverage before comparing groups. A missing arrival can reflect a cancellation or a recording error.
- Call receipt to arrival is the primary interval. Receipt to dispatch and dispatch to arrival help isolate delays. The latter includes mobilization. Medians and percentiles of separate intervals need not add up.
- The 90th percentile is the sorted value at rank ceil(0.90 × n), starting at 1. Review extreme values against logs before action. The four six-hour bands use the local call time in Pakistan, with inclusive starts and exclusive ends. They are analytical bins, not verified staff shifts.
- Groups with fewer than ten valid observations omit their timing statistics. This reporting convention alone cannot guarantee anonymity or statistical precision. Keep all output local and follow the custodian's disclosure rules.

## Test a deployment change

Use earlier months to identify repeated demand by coarse zone and time band. Confirm coverage of stations, road routes and ambulance availability. Freeze candidate locations before evaluating later months. Replay current and proposed staging on the same calls, shifts and fleet. Report paired differences in median and p90 minutes, unserved calls and rural coverage. Distinguish modeled changes from results observed in a monitored pilot.
