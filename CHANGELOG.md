# Changelog

All notable changes to this project will be documented here.

## Unreleased

- Fixed the incremental post engagement mart so comment-only changes update counts on the next
  run, including for previously built marts.
- Upgraded the locked stack to dlt 1.33.0, dbt-databricks 1.13.1 and SDK 0.157.0.
  Raised the dlt and dbt adapter floors in the project and bundle.
- Made the DuckDB end-to-end example run against a local REST fixture by default, with
  `--live-rest` available for JSONPlaceholder. CI verifies the lock and adoption record.
- Fixed the dbt Make targets and refreshed the OAuth, profile and bundle setup guides.
- Added a radar evidence record (`updates/adoption.toml`) that keeps the newest observed upstream
  release apart from the adopted, validated version, and `make radar-check`, which compares it with
  `uv.lock`, the declared floors and the effective dbt materializations. The daily refresh runs it
  and never edits dependencies.
- Fixed empty first CDC snapshots by declaring the full schema and emitting a typed empty Arrow
  batch; a database-backed guard also verifies that a later nonempty snapshot can populate it.
- Added a complete-snapshot CDC example for Databricks and DuckDB, with insert/update/delete
  behavior, unchanged-row detection, explicit empty-snapshot handling, and `make dlt-cdc`.
  The DuckDB end-to-end lane runs it, and CI executes its database-backed behavior tests.
- Adopted dlt 1.32.0 and dbt-databricks 1.13.0 in the lockfile and project/Asset Bundle minimum
  versions, retaining dbt-core 1.12.0 and the adapter-compatible SDK 0.117.0. The adapter upgrade
  also raises certifi to 2026.10.23. Corrected the radar's table-only and certifi adoption claims.
- Made quality-gate metric collection honor `DUCKDB_PATH`, while retaining the explicit
  `--duckdb-path` override, so custom-path end-to-end runs evaluate the warehouse they built.
- Configured VS Code to use its bundled Ruff server, avoiding Windows executable locks during
  `uv sync`, and documented recovery for editors still holding the project executable open.
- Added a reproducible serverless Volume upload probe comparing SQL PUT with the SDK Files API,
  including byte and loaded-row verification, temporary-schema cleanup and a usage guide.
- Refreshed the lockfile to dlt 1.30.0, dbt-databricks 1.12.4, dbt-core 1.12.0, and the adapter-
  compatible Databricks SDK 0.117.0; raised project and Asset Bundle dependency floors to the
  versions this repository now validates; refreshed dbt_utils to 1.4.1 and dbt_date to 0.21.0.
- Added a per-resource Databricks Zerobus append example with stable event IDs, offline contract
  tests, exact target-table/least-privilege setup, configuration docs, and a `make dlt-zerobus`
  target. Live AWS validation covers an S3-backed catalog and documents the unsupported default-
  storage and `_dlt_*` nullability failure modes. Example-specific catalog/schema variables keep
  the Zerobus target independent from the project's normal raw-data destination.
- Set dlt's Databricks catalog default through its environment provider (`workspace`) for
  compatibility with 1.30's secret-value validation, while leaving the session timezone unset for
  serverless SQL warehouse compatibility.
- Anchored dlt's settings root to `ingestion/` and routed every example through the shared import
  helper, so `.dlt/config.toml`, local secrets, and the Databricks Runtime import workaround apply
  consistently when commands are launched from the repository root.
- Added a **warehouse-free DuckDB lane**: `DLT_DESTINATION=duckdb` routes the same dlt pipelines to
  a local DuckDB file, a `duckdb` dbt profile target builds the same models on it (with
  `samples.healthverity` resolved from a checked-in sample CSV via dbt-duckdb `external_location`),
  and the agentic quality gate evaluates the real dbt artifacts with real mart metrics
  (`orchestration/collect_gate_metrics.py`). `make e2e-duckdb` runs it; a new `e2e-duckdb` CI job
  executes it on every PR so examples are run, not just parsed.
- Added `--fail-on-block` to the agentic quality gate so pipelines/CI stop on a `block` decision.
- Modernized the dbt layer: **enforced model contracts** on the claims marts, **dbt unit tests**
  (dbt 1.8+) for the staging casts and claim-reversal rollup, **source freshness** derived from
  dlt's `_dlt_load_id`, and an exposure declaring the quality gate as a mart consumer.
- Closed the agentic loop on Databricks: a `quality_gate` job task (orchestration/gate_on_databricks.py)
  runs after `dbt_build` in the Asset Bundle and fails the job on `block`; the gate also gained an
  optional `--llm` flag that sends the packet prompt to Claude (`uv sync --extra llm`).
- Fixed the Spark landing fallback omitting dlt's `_dlt_id` bookkeeping column, which broke dlt's
  MERGE against Spark-created raw tables on the next dlt-lane run.
- Renamed `ingestion/_common.databricks_pipeline()` to `demo_pipeline()` (destination now selected
  by `DLT_DESTINATION`).
- Prepared the repository for open source publication.
- Added README branding, a GitHub social preview image, and architecture diagram assets.
- Added GitHub issue templates and CI secret scanning.
- Standardized examples on Python 3.12 and the `workspace` Unity Catalog default.

## 0.1.0

- Initial runnable examples for dlt ingestion, dbt transformations, Databricks orchestration, claims
  analytics, notebooks, and update tracking.
