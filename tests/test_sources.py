import tempfile
import unittest
from pathlib import Path
from sources import DISTRICT, TYPES, fetch, validate


class SourceChecks(unittest.TestCase):
    def setUp(self):
        self.row = dict.fromkeys(TYPES, "1")
        self.row.update(District="Narowal", Province="Punjab", Emergency_Calls="7")

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            validate([self.row, self.row], [])

    def test_inconsistent_total(self):
        with self.assertRaises(ValueError):
            validate([dict(self.row, Medical="2")], [])

    def test_separate_years_and_quarantine_errors(self):
        row = dict(Province="Punjab", Year_Type="Fiscal", Year="2012-13",
                   Total_Accidents="5", Fatal_Accidents="2", Non_Fatal_Accidents="3")
        issues, trend = validate([self.row], [row, dict(row, Year_Type="Calendar"),
                                              dict(row, Year="2013-14", Total_Accidents="7")])
        self.assertEqual(trend, [("2012-13", 5)])
        self.assertEqual(len(issues), 1)

    def test_changed_cache_preserved(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / DISTRICT
            path.write_text("edited")
            with self.assertRaises(ValueError):
                fetch(path.parent)
            self.assertEqual(path.read_text(), "edited")
