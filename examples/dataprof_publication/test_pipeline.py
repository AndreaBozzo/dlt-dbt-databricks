import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import duckdb
from filelock import FileLock
from pipeline import publish


class PipelineTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.work_dir = Path(directory.name)
        self.db_path = self.work_dir / "warehouse.duckdb"

    def run_pipeline(self, scenario, expected_exit, *extra):
        previous = set(self.work_dir.glob("attempts/*"))
        command = [
            sys.executable,
            str(Path(__file__).with_name("pipeline.py")),
            "--work-dir",
            str(self.work_dir),
            "--scenario",
            scenario,
            *extra,
        ]
        run = subprocess.run(command, capture_output=True, text=True, timeout=60)
        self.assertEqual(run.returncode, expected_exit, run.stdout + run.stderr)
        (attempt,) = set(self.work_dir.glob("attempts/*")) - previous
        return attempt, json.loads((attempt / "outcome.json").read_text())

    def published(self):
        with duckdb.connect(str(self.db_path), read_only=True) as db:
            sales = db.sql("""
                select order_count, revenue_cents from published.daily_sales order by order_date
            """).fetchall()
            history = db.sql("""
                select attempt_id, source_sha256 from published.history order by published_at
            """).fetchall()
            return sales, history

    def test_quality_failures_hold_the_last_publication(self):
        failed_attempt, failure = self.run_pipeline("null_amount", 1)
        self.assertEqual(failure["dataprof"], "fail")
        self.assertFalse((failed_attempt / "dbt-target").exists())
        with duckdb.connect(str(self.db_path), read_only=True) as db:
            self.assertEqual(
                db.sql("""
                select count(*) from information_schema.schemata where schema_name = 'published'
            """).fetchall(),
                [(0,)],
            )

        _, initial = self.run_pipeline("healthy", 0, "--max-profile-rows", "3")
        before = self.published()
        self.assertEqual(before[0], [(2, 1550), (1, 800)])
        self.assertEqual(before[1], [(initial["attempt_id"], initial["source_sha256"])])

        partial_attempt, partial = self.run_pipeline("updated", 2, "--max-profile-rows", "1")
        self.assertEqual(partial["dataprof"], "inconclusive")
        self.assertFalse((partial_attempt / "dbt-target").exists())
        self.assertEqual(self.published(), before)

        dbt_attempt, duplicate = self.run_pipeline("duplicate_key", 1)
        self.assertEqual(duplicate["dataprof"], "pass")
        results = json.loads((dbt_attempt / "dbt-target" / "run_results.json").read_text())
        self.assertTrue(
            any(
                node["status"] == "fail" and "unique_stg_orders_order_id" in node["unique_id"]
                for node in results["results"]
            )
        )
        self.assertEqual(self.published(), before)

        _, updated = self.run_pipeline("updated", 0)
        _, replayed = self.run_pipeline("updated", 0)
        self.assertEqual(updated["source_sha256"], replayed["source_sha256"])
        self.assertNotEqual(updated["attempt_id"], replayed["attempt_id"])
        after = self.published()
        self.assertEqual(after[0], [(2, 1550), (1, 900)])
        self.assertEqual(len(after[1]), 3)

        with duckdb.connect(str(self.db_path)) as db:
            db.execute("update candidate.daily_sales set revenue_cents = 0")
        with self.assertRaises(duckdb.ConstraintException):
            publish(self.db_path, replayed["attempt_id"], replayed["source_sha256"])
        self.assertEqual(self.published(), after)

    def test_overlapping_run_is_rejected_before_loading(self):
        with FileLock(str(self.work_dir / "pipeline.lock")):
            _, outcome = self.run_pipeline("healthy", 3)
        self.assertEqual(outcome["stage"], "lock")
        self.assertFalse(self.db_path.exists())


if __name__ == "__main__":
    unittest.main()
