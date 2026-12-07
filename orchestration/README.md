# Orchestration

How the dlt ingestion and dbt transformation steps are run together.

## Local: `run_e2e.py`

[`run_e2e.py`](run_e2e.py) runs the REST API dlt pipeline, then checks source freshness and runs
`dbt build` on the Databricks warehouse.

```bash
make e2e        # or: uv run python orchestration/run_e2e.py
```

## Warehouse-free lane: `run_e2e.py --lane duckdb`

The DuckDB lane serves a small JSONPlaceholder-shaped fixture over loopback HTTP. dlt follows the
same parent/child endpoints as the workspace example, loads REST data, and runs its incremental
merge and complete-snapshot CDC examples. dbt builds with its `duckdb` target against the same
file (the `samples.healthverity` source resolves to a checked-in sample CSV via dbt-duckdb's
`external_location`), then [`collect_gate_metrics.py`](collect_gate_metrics.py) queries the built
marts and the [agentic quality gate](agentic_quality_gate.py) evaluates the **real**
`run_results.json` + metrics, failing the run on a `block` decision (`--fail-on-block`).

```bash
make e2e-duckdb   # or: uv run python orchestration/run_e2e.py --lane duckdb
```

Once dependencies are installed, this is the offline run that CI executes on every PR. In a fresh
`local/dlt_dbt_fixture.duckdb`, `analytics.mart_post_engagement` contains two posts with comment
counts of 1 and 0. The gate packet lands in `local/gate_packet.md` and is uploaded by CI.

To load the live public API into the default `local/dlt_dbt.duckdb`:

```bash
uv run python orchestration/run_e2e.py --lane duckdb --live-rest
```

Set `DUCKDB_PATH` before either run to use a different file. Give fixture and live runs separate
files so their sample rows stay isolated.

It runs dbt through the same Python environment that launched the script, so `uv run python
orchestration/run_e2e.py` uses the repo-managed dbt install and the same env/credentials used
everywhere else.

Use `make doctor` before the first run to check the local environment, dbt parse readiness, dbt Power
User manifest generation, Databricks CLI availability, and bundle host/auth configuration.

## REST ingestion freshness

Both quality gates and `dbt source freshness --select source:raw` read the latest
`committed_at` for `rest_api` from `raw.ingestion_audit`. Posts and comments share a
timestamp because they land in the same ingestion run. The engagement mart compares each post's
`_dlt_load_id` and current comment counts against its stored row, so comment-only changes also
trigger a merge.

The dlt route records the destination's completion time for a successful package containing
a REST data job. A no-op with no source data job leaves freshness unchanged. An explicitly
materialized empty batch counts when it commits. The Spark route writes both Delta tables,
including typed empty results, before appending its completion record. If a data write or the
audit write fails, the run fails and the previous audit timestamp remains in effect.

Run REST ingestion once when upgrading an existing warehouse to populate the audit before
running freshness checks. The prior row timestamps cannot establish a successful run.

## Production: Databricks Workflows / Asset Bundles

Don't ship the local script to prod. Instead model the two steps as a **Databricks Job (Lakeflow
Jobs / Workflows)** with a task dependency, or package them as a **Databricks Asset Bundle (DAB)**:

- **Task 1 — dlt ingest**: a Python task running the pipeline (e.g. on a small job cluster or
  serverless). Inside a Databricks notebook/job dlt can run **zero-config** (no explicit credentials).
- **Task 2 — dbt build**: dbt has a native **dbt task type** in Workflows; point it at this project
  and a SQL warehouse. Set `depends_on: [dlt ingest]` so transforms only run after fresh data lands.

Sketch of a bundle (`databricks.yml`) job:

```yaml
# Schematic only — databricks.yml at the repo root is the validated, deployable version.
resources:
  jobs:
    dlt_dbt_pipeline:
      tasks:
        - task_key: dlt_ingest
          spark_python_task:
            python_file: ingestion/pipelines/rest_api_to_databricks.py
            # On serverless, land via Spark to sidestep dlt-destination volume staging:
            parameters: ["--catalog", "${var.catalog}", "--dataset-name", "raw", "--load-mode", "spark"]
        - task_key: dbt_build
          depends_on: [{ task_key: dlt_ingest }]
          dbt_task:
            project_directory: transformation/dbt_databricks
            warehouse_id: ${var.warehouse_id}
            commands: ["dbt deps", "dbt build"]
```

Set `DATABRICKS_HOST` or use a Databricks CLI profile before validating/deploying; Asset Bundles do
not support variable interpolation in `workspace.host`.

```bash
export DATABRICKS_HOST=https://YOUR_HOST.cloud.databricks.com
databricks bundle validate
databricks bundle deploy -t dev --var warehouse_id=YOUR_WAREHOUSE_ID
databricks bundle run dlt_dbt_pipeline -t dev
```

Other schedulers (Airflow, Dagster, Prefect) work too — the only contract is *dlt finishes before dbt
starts*.

For step-by-step bundle validation, deployment, production auth notes, and troubleshooting, see
[`docs/deploy-databricks-bundle.md`](../docs/deploy-databricks-bundle.md).
