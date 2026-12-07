import argparse
import json
import os
import subprocess
import sys
from datetime import UTC, date, datetime
from hashlib import sha256
from pathlib import Path
from tempfile import mkdtemp

import dataprof
import dlt
import duckdb
from filelock import FileLock, Timeout

DBT_PROJECT = Path(__file__).resolve().parent / "dbt"
SCENARIOS = ("healthy", "updated", "null_amount", "duplicate_key")
REQUIRED_COLUMNS = ("order_id", "order_date", "amount_cents")
GATE_POLICY = {
    "scope": "full_source",
    "min_rows": 1,
    "require_columns": list(REQUIRED_COLUMNS),
    "max_null_count": dict.fromkeys(REQUIRED_COLUMNS, 0),
}


def fixture(scenario):
    first_date = date(2026, 12, 1)
    second_date = date(2026, 12, 2)
    return [
        {"order_id": 1, "order_date": first_date, "amount_cents": 1200},
        {
            "order_id": 2,
            "order_date": first_date,
            "amount_cents": None if scenario == "null_amount" else 350,
        },
        {
            "order_id": 1 if scenario == "duplicate_key" else 3,
            "order_date": second_date,
            "amount_cents": 900 if scenario == "updated" else 800,
        },
    ]


def write_json(path, value):
    pending = path.with_suffix(".tmp")
    pending.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    pending.replace(path)


def load_bronze(db_path, attempt, orders):
    pipeline = dlt.pipeline(
        pipeline_name="stack_2027_orders",
        destination=dlt.destinations.duckdb(str(db_path)),
        dataset_name="bronze",
        pipelines_dir=str(attempt / "dlt"),
    )
    columns = {
        "order_id": {"data_type": "bigint"},
        "order_date": {"data_type": "date"},
        "amount_cents": {"data_type": "bigint"},
    }
    load = pipeline.run(orders, table_name="orders", write_disposition="replace", columns=columns)
    load.raise_on_failed_jobs()
    if not load.loads_ids:
        raise RuntimeError("dlt produced no load package for this snapshot")
    return load.loads_ids


def profile_bronze(db_path, digest, max_profile_rows):
    with duckdb.connect(str(db_path), read_only=True) as db:
        with db.sql("select order_id, order_date, amount_cents from bronze.orders").to_arrow_reader(
            batch_size=min(max_profile_rows + 1, 2048)
        ) as reader:
            # One extra row lets a snapshot exactly at the budget prove EOF.
            return dataprof.profile(
                reader,
                max_rows=max_profile_rows + 1,
                source_version=digest,
                reference_date=date(2026, 12, 7),
            )


def build_candidate(db_path, attempt):
    dbt = Path(sys.executable).with_name("dbt.exe" if os.name == "nt" else "dbt")
    return subprocess.run(
        [
            str(dbt),
            "build",
            "--project-dir",
            str(DBT_PROJECT),
            "--profiles-dir",
            str(DBT_PROJECT),
            "--target-path",
            str(attempt / "dbt-target"),
            "--log-path",
            str(attempt / "dbt-logs"),
            "--no-use-colors",
        ],
        env={
            **os.environ,
            "STACK_2027_DB": str(db_path),
            "DBT_SEND_ANONYMOUS_USAGE_STATS": "false",
        },
        check=False,
    ).returncode


def publish(db_path, attempt_id, digest):
    with duckdb.connect(str(db_path)) as db:
        db.execute("begin transaction")
        db.execute("create schema if not exists published")
        db.execute("""
            create or replace table published.daily_sales as
            select order_date, order_count, revenue_cents from candidate.daily_sales
        """)
        db.execute("""
            create table if not exists published.history (
                attempt_id varchar primary key,
                source_sha256 varchar not null,
                published_at timestamptz not null default current_timestamp
            )
        """)
        db.execute(
            "insert into published.history (attempt_id, source_sha256) values (?, ?)",
            [attempt_id, digest],
        )
        db.execute("commit")


def run(work_dir, scenario, max_profile_rows):
    orders = fixture(scenario)
    digest = sha256(json.dumps(orders, sort_keys=True, default=date.isoformat).encode()).hexdigest()
    db_path = work_dir / "warehouse.duckdb"
    attempts = work_dir / "attempts"
    attempts.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    attempt = Path(mkdtemp(prefix=f"{timestamp}-", dir=attempts))
    outcome = attempt / "outcome.json"
    evidence = {
        "attempt_id": attempt.name,
        "scenario": scenario,
        "source_sha256": digest,
        "expected_source_rows": len(orders),
    }

    try:
        # Keep partially built relations private. Serialize cooperating runs against this file.
        with FileLock(str(work_dir / "pipeline.lock"), timeout=0):
            evidence["stage"] = "load"
            evidence["dlt_load_ids"] = load_bronze(db_path, attempt, orders)
            evidence["stage"] = "profile"
            report = profile_bronze(db_path, digest, max_profile_rows)
            gate = report.check(**GATE_POLICY)
            write_json(
                attempt / "policy.json", {**GATE_POLICY, "max_profile_rows": max_profile_rows}
            )
            write_json(attempt / "gate.json", gate.to_dict())
            evidence["profile_rows_seen"] = report.rows
            evidence["dataprof"] = gate.verdict
            if report.source_exhausted and report.rows != len(orders):
                evidence["error"] = "bronze row count differs from the source snapshot"
                result = 1
            elif gate.verdict != "pass":
                result = 1 if gate.verdict == "fail" else 2
            else:
                evidence["stage"] = "dbt"
                dbt_status = build_candidate(db_path, attempt)
                evidence["dbt_exit_code"] = dbt_status
                if dbt_status != 0:
                    results_path = attempt / "dbt-target" / "run_results.json"
                    dbt_results = (
                        json.loads(results_path.read_text(encoding="utf-8"))
                        if results_path.exists()
                        else {}
                    )
                    nodes = dbt_results.get("results", [])
                    has_failed_test = any(
                        node["status"] == "fail" and node["unique_id"].startswith("test.")
                        for node in nodes
                    )
                    has_error = any(node["status"] in {"error", "runtime error"} for node in nodes)
                    result = 1 if has_failed_test and not has_error else 3
                else:
                    evidence["stage"] = "publish"
                    publish(db_path, attempt.name, digest)
                    result = 0
    except Timeout:
        evidence.update(stage="lock", error="another pipeline invocation holds the workspace")
        result = 3
    except Exception as error:
        evidence["error"] = f"{type(error).__name__}: {error}"
        result = 3

    evidence["status"] = {0: "published", 1: "rejected", 2: "inconclusive", 3: "error"}[result]
    write_json(outcome, evidence)
    print(f"{evidence['status']} {outcome}", flush=True)
    return result


def main():
    parser = argparse.ArgumentParser(description="Publish a tested daily sales mart.")
    parser.add_argument("--scenario", choices=SCENARIOS, default="healthy")
    parser.add_argument("--work-dir", type=Path, default=Path("local/dataprof-publication"))
    parser.add_argument("--max-profile-rows", type=int, default=10_000)
    args = parser.parse_args()
    if args.max_profile_rows < 1:
        parser.error("--max-profile-rows must be positive")
    os.environ["RUNTIME__DLTHUB_TELEMETRY"] = "false"
    return run(args.work_dir.resolve(), args.scenario, args.max_profile_rows)


if __name__ == "__main__":
    sys.exit(main())
