# Transformation (dbt on Databricks)

dbt project using the `dbt-databricks` adapter. It reads the `raw` schema that dlt loads
([../../ingestion/](../../ingestion/)) and builds `staging → intermediate → marts`.

## Layout

```
models/
├── sources.yml                       # dlt-owned `raw` schema + samples.healthverity (the handoffs)
├── staging/      stg_rest_posts, stg_rest_comments, stg_claims        (+ tests)
├── intermediate/ int_post_comment_counts, int_claims
└── marts/        mart_post_engagement (incremental merge),
                  mart_claims_by_payer, mart_member_summary            (+ tests)
macros/    cents_to_dollars.sql        # example reusable macro
snapshots/ snap_customers.sql          # SCD2 example (disabled until raw.customers exists)
```

### Two domains

- **jsonplaceholder** (`*_rest_*`, `*_post_*`) — models on the dlt REST API output.
- **insurance** (`*_claims`, `mart_claims_by_payer`, `mart_member_summary`) — a real analytics layer
  on `samples.healthverity` synthetic claims (~410k rows). Shows type casting from all-string source
  data, surrogate keys, payer/member metrics, and `warn`-severity DQ tests for claim reversals
  (negative/NULL money is expected in real claims data).

Materializations (set in `dbt_project.yml`): staging/intermediate = `view`, marts = `table`;
`mart_post_engagement` overrides to `incremental` + `merge`.
Each run recomputes comment aggregates and compares them and post load IDs with the existing mart,
then merges new or changed rows. This catches comment updates that arrive independently of posts and
repairs stale counts in an existing mart on its next incremental run.

## Run

```bash
make dbt-deps     # install the dbt packages in package-lock.yml
make dbt-parse    # validate without touching the warehouse
make dbt-debug    # check connectivity and authenticate
make dbt-build    # run + test all models
make dbt-test     # tests only
```

Or directly (note the dirs flags the Makefile passes):

```bash
uv run dbt build \
  --project-dir transformation/dbt_databricks \
  --profiles-dir transformation/dbt_databricks
```

## Config

`profiles.yml` (copy from `.example`) reads the exported `DATABRICKS_HOST`, `DATABRICKS_HTTP_PATH`,
`DATABRICKS_CATALOG` and `DATABRICKS_SCHEMA` variables. The `dev` target uses browser OAuth.
The raw source schema comes from `DLT_DATASET_NAME`. See the
[setup guide](../../docs/setup-databricks.md) for exporting `.env` and configuring M2M.

## Databricks adapter behavior

Adapter 1.13.1 supports a model-level `use_materialization_v2` setting on table and incremental
models. The regular builds use the adapter's default. To compare creation and replacement behavior,
use a disposable Databricks schema and run an ordinary build, followed by a selected full refresh:

```bash
uv run dbt build --project-dir transformation/dbt_databricks \
  --profiles-dir transformation/dbt_databricks --select mart_post_engagement
uv run dbt build --project-dir transformation/dbt_databricks \
  --profiles-dir transformation/dbt_databricks --select mart_post_engagement --full-refresh
```

Compare the generated DDL in the dbt logs, then repeat with the model config set to the other
materialization path. This comparison requires a Databricks SQL warehouse.

The repo's `uv` environment and CI exercise Python dbt Core. See the upstream
[Fusion documentation](https://docs.getdbt.com/docs/fusion/about-fusion) for its compatibility and setup.
