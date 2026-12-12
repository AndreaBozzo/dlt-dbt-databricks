# A data stack with a tested publication step

A small, local batch reference for dlt, dataprof, dbt Core and DuckDB. It loads a synthetic order snapshot, profiles the **loaded** rows, builds and tests a daily sales mart in a candidate schema, then publishes the mart and records the promotion in one DuckDB transaction.

## Run locally

Use Python 3.12 and uv from the repository root. Dependency installation uses PyPI. The pipeline and acceptance test can then run offline with synthetic inputs.

```bash
uv sync --locked --extra duckdb --extra dataprof
uv run --offline --locked --extra duckdb --extra dataprof python examples/dataprof_publication/pipeline.py
uv run --offline --locked --extra duckdb --extra dataprof python -m unittest discover -s examples/dataprof_publication -v
```

Open the warehouse between runs to query the published mart.

```bash
uv run --offline --locked --extra duckdb --extra dataprof python -c "import duckdb; print(duckdb.connect('local/dataprof-publication/warehouse.duckdb', read_only=True).sql('select * from published.daily_sales order by order_date'))"
```

| Command arguments after `pipeline.py` | Expected exit | What happens |
|---|---:|---|
| `--scenario healthy` | 0 | Three orders publish as two days totaling 2,350 cents |
| `--scenario null_amount` | 1 | dataprof finds a null amount and dbt is skipped |
| `--scenario updated --max-profile-rows 1` | 2 | The bounded Arrow scan cannot establish completeness and dbt is skipped |
| `--scenario duplicate_key` | 1 | dataprof passes its bronze policy and dbt rejects a repeated order ID |
| `--scenario updated` | 0 | The corrected snapshot publishes a total of 2,450 cents |
| Another run already holds the workspace lock | 3 | This attempt stops before loading |

The row budget leaves room for one lookahead row so a source exactly at the budget can demonstrate exhaustion. The acceptance test verifies rejection on the first run, last-good publication after a failed or inconclusive attempt, successful replay, overlapping local runners, and rollback when the publication ledger insert fails after writing the new table.

## Read the evidence

Each attempt writes an `outcome.json` with the source digest, expected row count, stage and result. If profiling runs, the directory also contains `gate.json` and `policy.json`. If dbt runs, it retains dbt logs, `manifest.json` and `run_results.json`. The database's `published.history` records committed publications, including a commit that survives a process failure before its outcome file is written.

Inputs are full snapshots. Replaying a snapshot produces the same mart and a new publication record with the same input digest. Bronze and candidate are working schemas and can contain rejected input. The public mart is a table copy so the next candidate build cannot change its contents through a live dependency. The file lock serializes cooperating runners on one machine. Read the DuckDB file between runs or serve readers through a production database.

The example uses the repository lockfile and exercises its dbt Core v1 DuckDB lane. The `dataprof` extra adds the profiling gate and a local writer lock.

See [platform-feasibility.md](platform-feasibility.md) for what carries to Databricks, Snowflake, AWS, GCP and Azure.
