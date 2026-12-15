import csv
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Examples(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.work = Path(self.temp.name)

    def run_tool(self, tool, *args):
        return subprocess.run([sys.executable, str(ROOT / "tools" / tool), *map(str, args)],
                              capture_output=True, text=True, cwd=self.work)

    def source(self, content):
        path = self.work / "input.csv"
        path.write_text(content, encoding="utf-8")
        return path

    def test_documented_clean_and_report(self):
        target = self.work / "clean.csv"
        done = self.run_tool("clean_csv.py", ROOT / "examples/messy.csv", target)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn("Wrote 5 data records", done.stdout)
        rows = list(csv.reader(io.StringIO(target.read_text())))
        self.assertEqual(rows[0], ["date", "reference", "description", "amount", "category"])
        self.assertEqual(rows[1], ["2027-01-03", "000041", "Corner shop, groceries", "-24.50", "groceries"])
        result = self.run_tool("monthly_totals.py", target)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "month,category,signed_total\n2027-01,groceries,-20.00\n2027-01,income,2000.00\n2027-01,transport,-3.20\n2027-02,groceries,-10.00\n")

    def test_bom_quoted_comma_and_multiline_text(self):
        source = self.source('\ufeffreference,description\n00004,"  shop, east\nsecond line  "\n')
        target = self.work / "out.csv"
        result = self.run_tool("clean_csv.py", source, target)
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = list(csv.reader(io.StringIO(target.read_text())))
        self.assertEqual(rows[1], ["00004", "shop, east\nsecond line"])

    def test_header_collision_creates_no_output(self):
        source = self.source("id, id \n1,2\n")
        target = self.work / "out.csv"
        result = self.run_tool("clean_csv.py", source, target)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(target.exists())

    def test_overwrite_refused_source_preserved(self):
        source = self.source("id,description\n0001, keep \n")
        before = source.read_bytes()
        result = self.run_tool("clean_csv.py", source, source)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(source.read_bytes(), before)

    def test_malformed_width_creates_no_output(self):
        source = self.source("id,description\n1,ok\n2,too,many\n")
        target = self.work / "out.csv"
        result = self.run_tool("clean_csv.py", source, target)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("record 3", result.stderr)
        self.assertFalse(target.exists())

    def test_invalid_amounts_never_print_partial_report(self):
        for amount in ["NaN", "Infinity", "", "1.005", "$5.00", "1e2", " 2.00", "+2"]:
            with self.subTest(amount=amount):
                source = self.source(f"date,amount,category\n2027-01-01,1.00,food\n2027-01-02,{amount},food\n")
                result = self.run_tool("monthly_totals.py", source)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, "")

    def test_bad_calendar_dates_rejected(self):
        for day in ["2027-02-29", "2028-02-30", "2027-1-01", "03/04/2027"]:
            with self.subTest(day=day):
                source = self.source(f"date,amount,category\n{day},1.00,food\n")
                result = self.run_tool("monthly_totals.py", source)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, "")

    def test_exact_cents_and_valid_leap_day(self):
        source = self.source("date,amount,category\n2028-02-29,0.10,food\n2028-02-29,0.20,food\n2028-02-29,-0.30,food\n")
        result = self.run_tool("monthly_totals.py", source)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "month,category,signed_total\n2028-02,food,0.00\n")

    def test_documented_duplicate_report_never_changes_input(self):
        source = ROOT / "examples/overlap.csv"
        before = source.read_bytes()
        result = self.run_tool("review_duplicates.py", source)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), {"data_records": 4, "identical_record_groups": [[3, 4]], "extra_copies_if_confirmed": 1, "rows_deleted": 0})
        self.assertEqual(source.read_bytes(), before)

    def test_duplicate_matching_uses_complete_records(self):
        source = self.source('id,description\n001,"same\ntext"\n002,"same\ntext"\n001,"same\ntext"\n')
        result = self.run_tool("review_duplicates.py", source)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["identical_record_groups"], [[2, 4]])


if __name__ == "__main__":
    unittest.main()
