import io
import json
from unittest import TestCase

from response import FIELDS, summarize


def report(lines):
    return summarize(io.StringIO(",".join(FIELDS) + "\n" + "\n".join(lines)))


class ResponseChecks(TestCase):
    def test_utc_conversion_and_midnight(self):
        rows = [f"test-{i},2025-01-01T23:59+05:00,2025-01-01T19:00Z,2025-01-01T19:{i:02d}Z"
                for i in range(1, 11)]
        data = report(rows)
        self.assertEqual(data["all"]["call_to_arrival"], {"median_min": 6.5, "p90_min": 10})
        self.assertEqual(data["all"]["dispatch_to_arrival"]["p90_min"], 9)
        self.assertEqual(data["call_hour_PKT"]["18–24"]["records"], 10)
        self.assertNotIn("test-", json.dumps(data))

    def test_quality_accounting(self):
        start = "2024-10-10T06:00+05:00"
        later = "2024-10-10T06:10+05:00"
        rows = [f"a,{start},{start},{later}"] * 2 + [
            f"b,{later},{start},{later}", f"c,{start},{start},",
            f"d,2024-10-10T06:00,{start},{later}", f"e,{start},{start},{later}",
            f"f,{start},{start},{later},extra"]
        data = report(rows)
        self.assertEqual(data["valid_rows"], 1)
        self.assertEqual(data["excluded_rows_by_reason"]["repeated_key"], 2)
        self.assertEqual(sum(data["excluded_rows_by_reason"].values()), 6)
        self.assertNotIn("median_min", json.dumps(data))

    def test_no_unexpected_fields(self):
        with self.assertRaises(ValueError):
            summarize(io.StringIO("event_key,call_at,dispatch_at,arrival_at,address\n"))

    def test_small_bands_suppressed(self):
        rows = [f"b{i},2025-05-01T{h}:00+05:00,2025-05-01T{h}:01+05:00,2025-05-01T{h}:04+05:00"
                for i, h in enumerate(["06"] * 9 + ["12"])]
        data = report(rows)
        self.assertEqual(data["all"]["call_to_dispatch"]["median_min"], 1)
        self.assertNotIn("median_min", json.dumps(data["call_hour_PKT"]))
