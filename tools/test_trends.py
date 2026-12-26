"""Small synthetic fixtures. No network calls."""
import csv
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from trends import compare, FILES

DAYS = ["2026-01-01", "2026-01-08"]
KEY = "SebGuo/career-os/career-os"


class TrendTest(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        for i, day in enumerate(DAYS):
            for file, fields in FILES.items():
                p = self.root / day / file
                p.parent.mkdir(parents=True, exist_ok=True)
                with p.open("w", newline="") as out:
                    writer = csv.writer(out)
                    writer.writerow(fields)
                    if "raw/" in file:
                        writer.writerow(["all-time", "other/career-os", "career-os", 99, 1])
                        writer.writerow(["all-time", "SebGuo/career-os", "career-os", i*5, 5-i])
                        writer.writerow(["hot", "SebGuo/career-os", "career-os", 99, 2])
                    elif "social" in file:
                        writer.writerow(["ss:"+KEY, 5, "true"])
                    else:
                        writer.writerow(["ss:"+KEY, 3])

    def row(self, key=KEY, panel=None):
        return next(r for r in compare(DAYS, self.root, panel)["rows"] if r["key"] == key)

    def test_exact_identity(self):
        row = self.row()
        self.assertEqual(row["delta"]["installs"], 5)
        self.assertEqual(row["delta"]["rank"], -1)
        self.assertIsNone(row["series"][0]["mentions"])
        self.assertIsNone(self.row("SebGuo/fintech-agent-skills/career-os")["delta"]["installs"])

    def test_duplicate(self):
        with (self.root / DAYS[0] / "raw/skills-sh.csv").open("a") as f:
            f.write("all-time,SebGuo/career-os,career-os,99,3\n")
        with self.assertRaises(ValueError):
            self.row()

    def test_panel(self):
        panel = self.root / "panel.csv"
        for b, value, delta in [("A", 2, 1), ("B", 2, None)]:
            panel.write_text(f"date,key,panel,verified,observed\n{DAYS[0]},{KEY},A,1,3\n{DAYS[1]},{KEY},{b},{value},3\n")
            self.assertEqual(self.row(panel=panel)["delta"]["citations"], delta)
        panel.write_text(f"date,key,panel,verified,observed\n{DAYS[0]},{KEY},A,4,3\n")
        with self.assertRaises(ValueError):
            self.row(panel=panel)

    def test_missing_source(self):
        (self.root / DAYS[0] / "rankings/best-100.csv").unlink()
        with self.assertRaises(FileNotFoundError):
            self.row()


if __name__ == "__main__":
    unittest.main()
