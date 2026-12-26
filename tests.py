"""Small regression checks for the paper-use calculation."""
import unittest

from main import physical_sheets_for_job, load_jobs
from pathlib import Path


class SheetCountTests(unittest.TestCase):
    def test_single_sided(self):
        self.assertEqual(physical_sheets_for_job(5, 2, "Single-sided", "Photocopy"), 10)

    def test_double_sided_odd_page_count_rounds_up(self):
        self.assertEqual(physical_sheets_for_job(5, 1, "Double-sided", "Photocopy"), 3)

    def test_non_a4_job_is_excluded(self):
        self.assertEqual(physical_sheets_for_job(1, 3, "NA", "Other"), 0)

    def test_supplied_dataset_totals(self):
        jobs, skipped = load_jobs(Path(__file__).with_name("data.csv"))
        self.assertEqual(len(jobs), 20)
        self.assertEqual(skipped, [])
        self.assertEqual(sum(job["sheets"] for job in jobs), 63)
        self.assertAlmostEqual(sum(job["price"] for job in jobs), 466.0)


if __name__ == "__main__":
    unittest.main()
