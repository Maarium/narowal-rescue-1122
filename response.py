"""Measure response intervals locally. No network access or row-level outputs."""
import argparse
import csv
import json
from collections import Counter
from datetime import datetime, timedelta, timezone
from math import ceil
from pathlib import Path
from statistics import median

FIELDS = ("event_key", "call_at", "dispatch_at", "arrival_at")
PKT = timezone(timedelta(hours=5))
BANDS = ("00–06", "06–12", "12–18", "18–24")
MIN_COUNT = 10


def timestamp(value):
    dt = datetime.fromisoformat(value.strip().replace("Z", "+00:00"))
    if dt.tzinfo is None:
        raise ValueError("UTC offset required")
    return dt.astimezone(PKT)


def metrics(events):
    if len(events) < MIN_COUNT:
        return {"status": "fewer than 10 valid records"}
    result = {"records": len(events)}
    for index, label in enumerate(("call_to_arrival", "call_to_dispatch", "dispatch_to_arrival")):
        times = sorted(event[index] for event in events)
        result[label] = {"median_min": round(median(times), 2),
                         "p90_min": round(times[ceil(0.9 * len(times)) - 1], 2)}
    return result


def summarize(records):
    reader = csv.DictReader(records)
    if tuple(reader.fieldnames or []) != FIELDS:
        raise ValueError("Required columns in order: " + ",".join(FIELDS))
    rows = list(reader)
    keys = Counter((r["event_key"] or "").strip() for r in rows)
    rejected = Counter()
    bands = {name: [] for name in BANDS}
    for row in rows:
        key = (row["event_key"] or "").strip()
        if None in row or not key:
            rejected["malformed_row_or_missing_key"] += 1
            continue
        if keys[key] > 1:
            rejected["repeated_key"] += 1
            continue
        if not all((row[f] or "").strip() for f in FIELDS[1:]):
            rejected["missing_timestamp"] += 1
            continue
        try:
            call, dispatch, arrival = (timestamp(row[f]) for f in FIELDS[1:])
        except (ValueError, OverflowError):
            rejected["invalid_time_or_missing_offset"] += 1
            continue
        if not call <= dispatch <= arrival:
            rejected["out_of_order"] += 1
            continue
        bands[BANDS[call.hour // 6]].append(tuple(
            delta.total_seconds() / 60 for delta in
            (arrival - call, dispatch - call, arrival - dispatch)))
    valid = [event for events in bands.values() for event in events]
    return {"input_rows": len(rows), "excluded_rows_by_reason": dict(rejected),
            "valid_rows": len(valid), "all": metrics(valid),
            "call_hour_PKT": {band: metrics(events) for band, events in bands.items()}}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    with args.file.open(encoding="utf-8-sig", newline="") as source:
        print(json.dumps(summarize(source), indent=2, ensure_ascii=False))
