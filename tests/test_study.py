"""Integration checks on the checksum-verified snapshot (downloaded on first run)."""
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch
from xml.etree import ElementTree

from analyze import main
from sources import ROOT, HASHES, load, read


class StudyChecks(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        cls.root = Path(cls.temp.name)
        load()
        (cls.root / "data").mkdir()
        for name in HASHES:
            shutil.copyfile(ROOT / "data" / name, cls.root / "data" / name)
        with patch("sources.urlopen", side_effect=AssertionError("Cache missed")):
            main(cls.root)

    def test_district_coverage(self):
        districts = read(self.root / "district_summary.csv")
        self.assertEqual(len(districts), 37)
        self.assertEqual({r["Group"] for r in districts}, {"1", "2"})
        target = next(r for r in districts if r["District"] == "Narowal")
        self.assertEqual(target["Emergency calls"], "193261")
        self.assertEqual(target["Road %"], "22.58")
        self.assertEqual(target["Medical %"], "59.80")

    def test_reproducible_reports(self):
        for name in ["audit.md", "groups.md", "findings.md", "comparison.svg"]:
            with self.subTest(name=name):
                self.assertEqual((self.root / "reports" / name).read_bytes(),
                                 (ROOT / "reports" / name).read_bytes())

    def test_chart(self):
        chart = ElementTree.parse(self.root / "reports" / "comparison.svg")
        self.assertEqual(len(chart.findall(".//{*}circle")), 13)
        self.assertIn("115,569", list(chart.getroot().itertext()))
