# Radar — top of mind

Rolling cross-tool summary. Newest snapshot on top. Details live in the per-tool files.
Available releases and adopted versions are recorded separately in [adoption.toml](adoption.toml)
and checked with `make radar-check`; see [README.md](README.md#available-versus-adopted).

---

## 2026-12-28 — dlt 1.34.0 and databricks-sdk 0.180.0 available; dbt-databricks unchanged

- **dlt 1.34.0** (2026-12-22) is available: no re-load of load jobs that finished before a crash,
  `foreign_datasets` for cross-dataset SQL, ClickHouse and `sql_database` improvements; no
  Databricks-specific change. The lock stays at **1.33.0**. See [dlt.md](dlt.md).
- **Databricks SDK 0.180.0** (2026-12-22) is available. The lock stays at **0.157.0** because
  dbt-databricks 1.13.2 (still the latest) requires `databricks-sdk<0.158.0`. See [databricks.md](databricks.md).
- **dbt-databricks 1.13.2** is still the latest release.
- **Examples:** no change warranted; no new proposals.

Sources:
- https://github.com/dlt-hub/dlt/releases/tag/1.34.0
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.180.0
- https://pypi.org/pypi/dbt-databricks/json

---

## 2026-12-21 — dbt-databricks 1.13.2 and databricks-sdk 0.179.0 available; dlt unchanged

- **dbt-databricks 1.13.2** (2026-12-18) is available: skips `OPTIMIZE` on Predictive-Optimization
  liquid-clustered tables; **breaking** — undeclared row filters and column masks are now kept on
  rebuilds. The repo uses none of these. See [dbt.md](dbt.md).
- **Databricks SDK 0.179.0** (2026-12-21) is available. The lock stays at **0.157.0** because
  dbt-databricks 1.13.2 still requires `databricks-sdk<0.158.0`. See [databricks.md](databricks.md).
- **dlt 1.33.0** is still the latest release.
- **Examples:** no change warranted; no new proposals.

Sources:
- https://github.com/databricks/dbt-databricks/releases/tag/v1.13.2
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.179.0
- https://github.com/dlt-hub/dlt/releases

---

## 2026-12-14 — databricks-sdk 0.176.0 available; dlt and dbt-databricks unchanged

- **Databricks SDK 0.176.0** (2026-12-14) is available, after 0.174.0 and 0.175.0. The lock stays
  at **0.157.0** because dbt-databricks 1.13.1 requires `databricks-sdk<0.158.0`; no newer adapter
  release raises that cap. See [databricks.md](databricks.md).
- **dlt 1.33.0** and **dbt-databricks 1.13.1** are still the latest releases.
- **Examples:** no change warranted; no new proposals.

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.176.0
- https://github.com/dlt-hub/dlt/releases
- https://github.com/databricks/dbt-databricks/releases

---

## 2026-12-07 — dlt 1.33.0 and dbt-databricks 1.13.1 adopted

- **dlt 1.33.0** runs merge follow-up SQL transactionally on DuckDB. Databricks is outside
  the destinations listed for that change. The release rejects mismatched root and nested
  write dispositions in cases that previously risked losing data. The REST example's posts and
  comments are separate resources with the same merge disposition. The DuckDB run covers full
  snapshot CDC, including deletes, alongside the REST parent/child path.
- **dbt-databricks 1.13.1** allows `use_materialization_v2` on individual table and incremental
  models and raises the SDK limit to `<0.158.0`. The two claims marts and post engagement mart are
  candidates for a live first-build and replacement check in a disposable schema.
- **Databricks SDK 0.173.0** is available. The lock resolves to **0.157.0**, the highest version
  allowed by the adapter. The deployment guide uses Databricks' current name, Declarative Automation
  Bundles. Databricks-target dbt parse works offline. Workspace authentication, bundle validation
  and deployment, Volume staging, and Zerobus still require a live workspace check on this stack.
- **Repo usage.** The DuckDB example now starts a loopback REST fixture and still exercises
  ingestion audit freshness, dbt models and the quality gate. `--live-rest` uses JSONPlaceholder.

Sources:
- https://github.com/dlt-hub/dlt/releases/tag/1.33.0
- https://github.com/databricks/dbt-databricks/releases/tag/v1.13.1
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.173.0
- https://docs.databricks.com/aws/en/dev-tools/bundles/faqs

---

## 2026-11-16 — databricks-sdk v0.165.0–v0.167.0 new; dlt and dbt unchanged

**dlt** — **1.32.0** (2026-10-29) unchanged. No new release; no example updates needed.
→ [dlt.md](dlt.md)

**dbt** — **dbt-databricks v1.13.0** (2026-10-29) unchanged. SDK cap **unchanged**
(`databricks-sdk>=0.68.0,<0.118.0`); repo stays on **0.117.0**. → [dbt.md](dbt.md)

**Databricks** — Three new SDK releases since v0.164.0. **v0.165.0** (2026-11-11): `pt_term`
on `serving.PtServedModel`; breaking: `custom_content_pack_path`/`custom_presets_path` removed
from `lakewatch.CommonConfig`. **v0.166.0** (2026-11-12): new `w.assume_group` workspace
service; `effective_resources` on `apps.App`; breaking: `output_ref` on `aifunctions.Batch`
now required, `continuous` removed from `lakewatch.RuleSchedule`, `expired` removed from
`aifunctions.BatchStatus`; Files API User-Agent bug fix. **v0.167.0** (2026-11-16): new
`statementexecutionv2` package + `w.statement_execution_v2` service; `http_adapter` for custom
HTTP transports; three Apps deployment scan methods; `iceberg_table_source` on ML `DataSource`;
pipeline `testing` mode fields; `image_uri` on compute `Environment`. All three exceed the
adapter cap; repo stays on **0.117.0**. Next gate: whenever dbt-databricks raises the cap
past v0.167.0. → [databricks.md](databricks.md)

**Repo follow-through** — no example changes warranted. The new `statementexecutionv2` service
and pipeline `testing` mode fields are SDK-level additions with no dlt/dbt ingestion overlap.
The pending Unity Catalog Volume serverless staging issue and the Zerobus append example
(`ingestion/advanced/zerobus_append.py`) remain unchanged.

---

## 2026-11-11 — databricks-sdk v0.164.0 new; dlt and dbt unchanged

**dlt** — **1.32.0** (2026-10-29) unchanged. No new release; no example updates needed.
→ [dlt.md](dlt.md)

**dbt** — **dbt-databricks v1.13.0** (2026-10-29) unchanged. SDK cap **unchanged**
(`databricks-sdk>=0.68.0,<0.118.0`); repo stays on **0.117.0**. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk v0.164.0** released **2026-11-10**. New fields: `output_type_text`
on `ml.Feature`; `service_principal` on `postgres.CdfConfig`; `group_name` on
`postgres.GenerateDatabaseCredentialRequest`. Breaking: `notebook_content` on
`cleanrooms.CleanRoomAssetNotebook` is now optional. No new services or methods. Exceeds the adapter
cap; repo stays on **0.117.0**. Next gate: whenever dbt-databricks raises the cap past v0.164.0.
→ [databricks.md](databricks.md)

**Repo follow-through** — no example changes warranted. v0.164.0's additions (ML feature output
type, Postgres credential/CDF service principal fields, clean room notebook content relaxation) have
no dlt/dbt overlap. The pending Unity Catalog Volume serverless staging issue and the Zerobus append
example (`ingestion/advanced/zerobus_append.py`) remain unchanged.

---

## 2026-11-09 — databricks-sdk v0.163.0 new; dlt and dbt unchanged

**dlt** — **1.32.0** (2026-10-29) unchanged. No new release; no example updates needed.
→ [dlt.md](dlt.md)

**dbt** — **dbt-databricks v1.13.0** (2026-10-29) unchanged. SDK cap **unchanged**
(`databricks-sdk>=0.68.0,<0.118.0`); repo stays on **0.117.0**. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk v0.163.0** released **2026-11-09**. Notable changes: files
experimental endpoints now on by default (WorkspaceClient.files follows workspace-advertised
endpoint order); new `softwareartifacts` package and two new workspace services
(`serverless_compute_service`, `software_artifacts`); 11 postgres migration/assessment methods;
`trigger_materialization_set()` on feature engineering; scaling-info fields on AI/vector search
endpoints; `paused` on `ml.CronSchedule`/`TableTrigger`; POST retry behaviour fixed (no retry
after read timeout). Breaking: `warehouse_id` on `lakewatch.Datasource` no longer required.
Exceeds the adapter cap; repo stays on **0.117.0**. Next gate: whenever dbt-databricks raises
the cap past v0.163.0. → [databricks.md](databricks.md)

**Repo follow-through** — no example changes warranted. v0.163.0's additions (software
artifacts service, postgres migration methods, feature engineering trigger, files endpoint
default, AI/vector search scaling fields, ML schedule pause) have no dlt/dbt overlap. The
pending Unity Catalog Volume serverless staging issue and the Zerobus append example
(`ingestion/advanced/zerobus_append.py`) remain unchanged.

---

## 2026-11-05 — databricks-sdk v0.162.0 new; dlt and dbt unchanged

**dlt** — **1.32.0** (2026-10-29) unchanged. No new release; no example updates needed.
→ [dlt.md](dlt.md)

**dbt** — **dbt-databricks v1.13.0** (2026-10-29) unchanged. SDK cap **unchanged**
(`databricks-sdk>=0.68.0,<0.118.0`); repo stays on **0.117.0**. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk v0.162.0** released **2026-11-05**. Single addition:
`undrop_metastore_by_id()` on `w.metastores`. No breaking changes. Exceeds the adapter
cap; repo stays on **0.117.0**. Next gate: whenever dbt-databricks raises the cap past
v0.162.0. → [databricks.md](databricks.md)

**Repo follow-through** — no example changes warranted. v0.162.0's metastore undrop
method has no dlt/dbt overlap. The pending Unity Catalog Volume serverless staging issue
and the Zerobus append example (`ingestion/advanced/zerobus_append.py`) remain unchanged.

---

## 2026-11-04 — databricks-sdk v0.160.0 + v0.161.0 new; dlt and dbt unchanged

**dlt** — **1.32.0** (2026-10-29) unchanged. No new release; no example updates needed.
→ [dlt.md](dlt.md)

**dbt** — **dbt-databricks v1.13.0** (2026-10-29) unchanged. SDK cap **unchanged**
(`databricks-sdk>=0.68.0,<0.118.0`); repo stays on **0.117.0**. → [dbt.md](dbt.md)

**Databricks** — Two new SDK releases. **v0.160.0** (2026-11-03): `view_name` added to
`IngestionDestination`; `notifications` added to `MaterializationSet`; no breaking changes.
**v0.161.0** (2026-11-04): Files transfers gain retry fallback (presigned URLs → Files API)
and temp-file writes on `download_to`; new `lakewatch` package and `w.lakewatch` workspace
service; batch methods for `w.ai_functions`; feature spec methods for `w.feature_engineering`.
Breaking: `critical` removed from `AiRuntimeTaskPriorityClass`. Both releases exceed the
adapter cap; repo stays on **0.117.0**. Next gate: whenever dbt-databricks raises the cap
past v0.161.0. → [databricks.md](databricks.md)

**Repo follow-through** — no example changes warranted. v0.160.0/v0.161.0's additions
(ingestion destination view name, materialization set notifications, lakewatch service, AI
functions batch methods, feature spec methods, file retry improvements) have no dlt/dbt
overlap. The `ingestion/advanced/cdc_merge.py` example is live since 2026-10-31. The pending
Unity Catalog Volume serverless staging issue and the Zerobus append example
(`ingestion/advanced/zerobus_append.py`) remain unchanged.

---

## 2026-11-02 — databricks-sdk v0.159.0 new; dlt and dbt unchanged

**dlt** — **1.32.0** (2026-10-29) unchanged. No new release; no example updates needed.
→ [dlt.md](dlt.md)

**dbt** — **dbt-databricks v1.13.0** (2026-10-29) unchanged. SDK cap **unchanged**
(`databricks-sdk>=0.68.0,<0.118.0`); repo stays on **0.117.0**. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk v0.159.0** released **2026-11-02**. New:
`computemigrations` and `genieagents` packages with new `w.compute_migrations` and
`w.genie_agents` workspace services; sandbox gains file upload/download methods;
network connectivity gains an update method; job completion triggers and AI function
tasks added across job types. Breaking (IAM v2): `parent`/`name` fields added to many
requests and models; several `account_id`/`workspace_id`/ID fields removed; method
argument order and paths changed on `account_iam_v2`/`workspace_iam_v2`. v0.159.0
exceeds the adapter cap; repo stays on **0.117.0**. Next gate: whenever dbt-databricks
raises the cap past v0.159.0. → [databricks.md](databricks.md)

**Repo follow-through** — no example changes warranted. v0.159.0's additions (compute
migrations, genie agents, sandbox file I/O, IAM v2 restructuring) have no dlt/dbt
overlap. The `ingestion/advanced/cdc_merge.py` example is live since 2026-10-31. The
pending Unity Catalog Volume serverless staging issue and the Zerobus append example
(`ingestion/advanced/zerobus_append.py`) remain unchanged.

---

## 2026-10-31: repo adopts the new minors and implements snapshot CDC

**Adopted versions:** dlt 1.32.0 and dbt-databricks 1.13.0 are now in the lockfile and the
project/Asset Bundle minimum versions. dbt-core stays on 1.12.0 and the SDK on 0.117.0.

**Proposal delivered:** `ingestion/advanced/cdc_merge.py` demonstrates complete-snapshot CDC
with deletions, change detection and explicit empty snapshots. It runs in the DuckDB end-to-end
lane and has been validated on a real Databricks SQL warehouse. → [dlt.md](dlt.md)

**Compatibility checked:** staging/intermediate models are views, correcting the previous
table-only assessment. Both claims views created and rebuilt successfully on Databricks with
adapter 1.13.0. The certifi floor is now adopted in the lockfile. → [dbt.md](dbt.md)

**Serverless experiment:** reproduced the Volume `PUT` connection refusal on the live AWS
workspace. Files API upload plus byte and `COPY INTO` row verification succeeded from the same
serverless task. The new probe records the upstream opening in dlt #4606. → [databricks.md](databricks.md)

---

## 2026-10-30 — dlt 1.32.0 + dbt-databricks v1.13.0 new minors; SDK unchanged

**dlt** — **1.32.0** (2026-10-29) new minor. No Databricks-specific destination changes.
Breaking: naive SCD2 timestamps no longer read as UTC (no SCD2 examples in this repo —
informational); drop operations now remove all destination tables for affected resources
(behavioral, no code change); jira/salesforce verified sources rewritten (not used here). Notable
non-Databricks additions: merge/partition placeholders, `trace metrics` command, ~3× faster Arrow
extract, `replace` preserves incremental state. The `cdc_merge.py` proposal (dlt 1.31.0 `cdc`
strategy on Databricks) remains flagged. → [dlt.md](dlt.md)

**dbt** — **dbt-databricks v1.13.0** (2026-10-29) new minor. SDK cap **unchanged**
(`databricks-sdk>=0.68.0,<0.118.0`); repo stays on **0.117.0**. Key additions: additive
`tblproperties` merging across config hierarchy levels; opt-in invocation telemetry. Breaking:
view `use_materialization_v2` behavior tightened — with the flag off, Unity Catalog views are
now altered in place; Hive metastore views fail. This repo has staging/intermediate views, so
view rebuilds need an upgrade check. `dbt-core` cap raised to `<1.12.7`;
`databricks-sql-connector` floor raised to `>=4.2.2`. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk v0.158.0** (2026-10-29) unchanged; already logged yesterday.
Repo stays on **0.117.0** (adapter cap `<0.118.0`). No new SDK release today. Next gate:
whenever dbt-databricks raises the cap past v0.158.0. → [databricks.md](databricks.md)

**Repo follow-through** — no example changes warranted. dlt 1.32.0 has no Databricks-specific
additions; its breaking changes don't affect this repo's examples. dbt-databricks v1.13.0's view
changes need validation against the actual view models. The `cdc_merge.py` proposal (dlt 1.31.0 `cdc` strategy on
Databricks) remains flagged in dlt.md. The Zerobus append example
(`ingestion/advanced/zerobus_append.py`) and the pending Unity Catalog Volume serverless staging
issue remain unchanged.

---

## 2026-10-29 — databricks-sdk v0.158.0 new; dlt and dbt unchanged

**dlt** — **1.31.0** (2026-10-07) unchanged. No new release; no example updates needed.
→ [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.8** (2026-10-24) unchanged. SDK cap **unchanged**
(`databricks-sdk>=0.68.0,<0.118.0`); repo remains on **0.117.0**. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk v0.158.0** released **2026-10-29**. New: two
account-level budget methods (`get_budget_spend_status()`, `list_budget_spend_statuses()`)
on `a.budgets`. Bug fixes: parallel file download correctness (presigned-URL fallback,
GCP URL refresh, special-character path handling), CLI auth shim detection. No breaking
changes. v0.158.0 exceeds the adapter cap; repo stays on **0.117.0**. Next gate: whenever
dbt-databricks raises the cap past v0.158.0. → [databricks.md](databricks.md)

**Repo follow-through** — no example changes warranted. v0.158.0's additions (account
budget spend status methods, file-download bug fixes, CLI auth fix) have no dlt/dbt
overlap. The `cdc_merge.py` proposal (dlt 1.31.0 `cdc` strategy on Databricks) remains
flagged in dlt.md. The Zerobus append example (`ingestion/advanced/zerobus_append.py`)
and the pending Unity Catalog Volume serverless staging issue remain unchanged.

---

## 2026-10-26 — dbt-databricks 1.12.8 + databricks-sdk v0.157.0 new; dlt unchanged

**dlt** — **1.31.0** (2026-10-07) unchanged. No new release; no example updates needed.
→ [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.8** released **2026-10-24**. SDK cap **unchanged**
(`databricks-sdk>=0.68.0,<0.118.0`); repo remains on **0.117.0**. Single fix: minimum
`certifi` version raised to `>=2026.10.23` for a CA certificate security patch. No logic
changes; no impact on this repo's examples. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk v0.157.0** released **2026-10-24**. New: eight
permission-management methods on `w.agent_kit` (memory-store and session-store grants/revokes);
four materialization-set CRUD methods on `w.feature_engineering`; new fields on data-quality
anomaly detection notifications, job SQL output, ML materialized features, pipeline start/update
selection paths, and sandbox metadata. Security: certifi floor raised. No breaking changes.
v0.157.0 exceeds the adapter cap; repo stays on **0.117.0**. Next gate: whenever dbt-databricks
raises the cap past v0.157.0. → [databricks.md](databricks.md)

**Repo follow-through** — no example changes warranted. v1.12.8's certifi bump is a dependency
hygiene fix with no code overlap. v0.157.0's additions (agent_kit permissions, feature
engineering materialization sets, pipeline selection path fields) have no dlt/dbt overlap. The
`cdc_merge.py` proposal (dlt 1.31.0 `cdc` strategy on Databricks) remains flagged in dlt.md.
The Zerobus append example (`ingestion/advanced/zerobus_append.py`) and the pending Unity
Catalog Volume serverless staging issue remain unchanged.

---

## 2026-10-22 — databricks-sdk v0.155.0 + v0.156.0 new; dlt and dbt unchanged

**dlt** — **1.31.0** (2026-10-07) unchanged. No new release; no example updates needed.
→ [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.7** (2026-10-12) unchanged. SDK cap **unchanged**
(`databricks-sdk>=0.68.0,<0.118.0`); repo remains on **0.117.0**. → [dbt.md](dbt.md)

**Databricks** — Two new SDK releases. **v0.155.0** (2026-10-21): SQL warehouse requests and
responses gain `customer_version_label`, `max_dbu`, and `cluster_size_multiplier`. Breaking:
`replication_config` removed from `sharing.CreateShare` and `sharing.ShareInfo` (the field was
added in v0.153.0 and reverted). **v0.156.0** (2026-10-22): vector search endpoints gain
`start_endpoint()` and `stop_endpoint()` methods; `include_external_spend` added to billing
budget configs; `starting`/`stopping` states added to AI Search and Vector Search endpoint
enums; `onedrive` ingestion source added for Pipelines. No breaking changes in v0.156.0. Both
releases exceed the adapter cap; repo stays on **0.117.0**. Next gate: whenever dbt-databricks
raises the cap past v0.156.0. → [databricks.md](databricks.md)

**Repo follow-through** — no example changes warranted. v0.155.0/v0.156.0's additions (SQL
warehouse sizing fields, vector search endpoint controls, OneDrive pipeline source) have no
dlt/dbt overlap. The `cdc_merge.py` proposal (dlt 1.31.0 `cdc` strategy on Databricks) remains
flagged in dlt.md. The Zerobus append example (`ingestion/advanced/zerobus_append.py`) and the
pending Unity Catalog Volume serverless staging issue remain unchanged.

---

## 2026-10-19 — databricks-sdk v0.154.0 new; dlt and dbt unchanged

**dlt** — **1.31.0** (2026-10-07) unchanged. No new release; no example updates needed.
→ [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.7** (2026-10-12) unchanged. SDK cap **unchanged**
(`databricks-sdk>=0.68.0,<0.118.0`); repo remains on **0.117.0**. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk v0.154.0** released **2026-10-19**. New: sandbox service gains
five filesystem methods (`create_directory`, `delete_path`, `get_metadata`,
`list_directory_contents`, `rename_path`); catalog connections gain `secrets` field; `governed_tags`
on `PolicyInfo`; disaster recovery `FailoverGroup` gains `has_replication_point_blocking_errors`
and `initial_replication_progress`; Jobs gains `duration_target` across `BaseRun`, `CreateJob`,
`JobSettings`, `RepairRun`, `Run`, `RunNow`, and `SubmitRun`. No breaking changes. v0.154.0
exceeds the adapter cap; repo stays on **0.117.0**. Next gate: whenever dbt-databricks raises
the cap past v0.154.0. → [databricks.md](databricks.md)

**Repo follow-through** — no example changes warranted. v0.154.0's additions (sandbox filesystem
methods, catalog connection secrets, policy governed tags, disaster recovery progress, job duration
target) have no dlt/dbt overlap. The `cdc_merge.py` proposal (dlt 1.31.0 `cdc` strategy on
Databricks) remains flagged in dlt.md. The Zerobus append example
(`ingestion/advanced/zerobus_append.py`) and the pending Unity Catalog Volume serverless
staging issue remain unchanged.

---

## 2026-10-16 — databricks-sdk v0.153.0 new; dlt and dbt unchanged

**dlt** — **1.31.0** (2026-10-07) unchanged. No new release; no example updates needed.
→ [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.7** (2026-10-12) unchanged. SDK cap **unchanged**
(`databricks-sdk>=0.68.0,<0.118.0`); repo remains on **0.117.0**. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk v0.153.0** released **2026-10-15**. New: issue management
methods (`create_issue`, `get_issue`, `search_issues`, `update_issue`) on `w.experiments`;
`reveal_role_password()` on `w.postgres`; `attachment` on `jobs.Subscription`;
`replication_config` on `sharing.CreateShare` and `sharing.ShareInfo`; `realtime` enum value
on five warehouse-type enums. Breaking: `effective_serverless_compute_id` removed from
`jobs.RunTask`. Bug fix: protobuf 7.x now accepted. v0.153.0 exceeds the adapter cap; repo
stays on **0.117.0**. Next gate: whenever dbt-databricks raises the cap past v0.153.0.
→ [databricks.md](databricks.md)

**Repo follow-through** — no example changes warranted. v0.153.0's additions (experiments issue
methods, Postgres password reveal, job subscription attachment, sharing replication config,
realtime warehouse type) have no dlt/dbt overlap. The `cdc_merge.py` proposal (dlt 1.31.0
`cdc` strategy on Databricks) remains flagged in dlt.md. The Zerobus append example
(`ingestion/advanced/zerobus_append.py`) and the pending Unity Catalog Volume serverless
staging issue remain unchanged.

---

## 2026-10-13 — dbt-databricks 1.12.7 + databricks-sdk v0.152.0 new; dlt unchanged

**dlt** — **1.31.0** (2026-10-07) unchanged. No new release; no example updates needed.
→ [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.7** released **2026-10-12**. SDK cap **unchanged**
(`databricks-sdk>=0.68.0,<0.118.0`); repo remains on **0.117.0**. Key fixes: deterministic
FK/PK constraint naming stops churn on incremental runs; session lock fix prevents stalls during
slow cluster shutdown; Hive metastore view replacement fixed on AWS. Breaking (custom macro
overrides only): snapshots drop `create_indexes`/`adapter.commit()` calls; seeds drop
`use_materialization_v2` branching. No impact on this repo — no column-level constraints and
no custom macro overrides affected. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk v0.152.0** released **2026-10-13**. New: `view` field on
agentkit managed-memory requests; `show_deleted` on app deployment listing; `scopes` on OAuth2
SP secrets; Slack/Teams notification destination settings. Breaking: `read_mask` removed from
agentkit managed-memory requests. v0.152.0 exceeds the adapter cap; repo stays on **0.117.0**.
Next gate: whenever dbt-databricks raises the cap past v0.152.0.
→ [databricks.md](databricks.md)

**Repo follow-through** — no example changes warranted. v1.12.7's constraint fixes are
informational (no column-level constraints in the dbt models). v0.152.0's agentkit/settings
additions have no dlt/dbt overlap. The `cdc_merge.py` proposal (dlt 1.31.0 `cdc` strategy
on Databricks) remains flagged in dlt.md. The Zerobus append example
(`ingestion/advanced/zerobus_append.py`) and the pending Unity Catalog Volume serverless
staging issue remain unchanged.

---

## 2026-10-10 — databricks-sdk v0.151.0 new; dlt and dbt unchanged

**dlt** — **1.31.0** (2026-10-07) unchanged. No new release; no example updates needed.
→ [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.6** (2026-10-01) unchanged. SDK cap still
`databricks-sdk>=0.68.0,<0.118.0`; repo remains on **0.117.0**. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk v0.151.0** released **2026-10-10**. Minimal change:
`model_service` enum value added to two Apps UC securable types
(`AppManifestAppResourceUcSecurableSpecUcSecurableType` and
`AppResourceUcSecurableUcSecurableType`), allowing Apps to reference model-serving endpoints
as UC securables. No breaking changes. v0.151.0 exceeds the adapter cap; repo stays on
**0.117.0**. Next gate: whenever dbt-databricks raises the cap past v0.151.0.
→ [databricks.md](databricks.md)

**Repo follow-through** — no example changes warranted. v0.151.0's UC securable-type addition
is an App service concern with no dlt/dbt overlap. The `cdc_merge.py` proposal (dlt 1.31.0
`cdc` strategy on Databricks) remains flagged in dlt.md. The Zerobus append example
(`ingestion/advanced/zerobus_append.py`) and the pending Unity Catalog Volume serverless
staging issue remain unchanged.

---

## 2026-10-09 — dlt 1.31.0 new minor; SDK v0.148.0–v0.150.0 new; dbt unchanged

**dlt** — **1.31.0** released **2026-10-07** — new minor. Key addition for this repo: the `cdc`
merge strategy (full-snapshot upsert + delete of absent rows) now supports Databricks. Delta
`upsert` + `hard_delete` also now honored (avoid with nested tables). Breaking changes in 1.31.0
(pendulum≥3 required, JSON timestamps use `+00:00`, `Incremental.last_value` semantics tightened)
do not affect this repo's examples. **Proposal:** add `ingestion/advanced/cdc_merge.py` to
demonstrate the `cdc` strategy on Databricks. → [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.6** (2026-10-01) unchanged. SDK cap still
`databricks-sdk>=0.68.0,<0.118.0`; repo remains on **0.117.0**. → [dbt.md](dbt.md)

**Databricks** — Three new SDK releases. **v0.148.0** (2026-10-07): `health_check` on
`apps.AppDeployment`; no breaking changes. **v0.149.0** (2026-10-08): `w.agent_kit` workspace
service + `agentkit` package; IAM v2 identity visibility filter methods; `parent_path` on pipeline
specs; `statement_timeout` on SQL warehouses; ML/catalog additions. Breaking: `w.mason` service
removed. **v0.150.0** (2026-10-09): `bedrock_mantle`/`pricing` on `ModelProviderServiceConfig`;
no breaking changes. All three exceed the adapter cap; repo stays on **0.117.0**. Next gate:
whenever dbt-databricks raises the cap past v0.150.0. → [databricks.md](databricks.md)

**Repo follow-through** — no example changes needed today. The `cdc_merge.py` proposal (dlt
1.31.0 `cdc` strategy on Databricks) is flagged in dlt.md; it needs no special infrastructure
and is a good candidate for the next deliberate example session. The Zerobus append example
(`ingestion/advanced/zerobus_append.py`) and the pending Unity Catalog Volume serverless staging
issue remain unchanged.

---

## 2026-10-06 — databricks-sdk v0.147.0 new; dlt and dbt unchanged

**dlt** — **1.30.0** (2026-08-11) unchanged. No new release since the 2026-08-26 entry; no
Databricks-specific changes; no example updates needed. → [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.6** (2026-10-01) unchanged. SDK cap still
`databricks-sdk>=0.68.0,<0.118.0`; repo remains on **0.117.0**. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk v0.147.0** released **2026-10-06**. New: `a.private_network_gateways`
account-level service for private network gateway management; `project_environment` on
`compute.Environment`; `dataframe_schema` on `ml.RequestSource`. No breaking changes. v0.147.0
exceeds the adapter cap; repo stays on **0.117.0**. Next SDK gate: whenever dbt-databricks raises
the cap past v0.147.0. → [databricks.md](databricks.md)

**Repo follow-through** — no example changes warranted. v0.147.0's additions (private network
gateways, compute environment field, ML request source schema) have no dlt/dbt overlap. The Zerobus
append example (`ingestion/advanced/zerobus_append.py`) and the pending Unity Catalog Volume
serverless staging issue remain unchanged.

---

## 2026-10-02 — dbt-databricks 1.12.6 + databricks-sdk v0.146.0 new; dlt unchanged

**dlt** — **1.30.0** (2026-08-11) unchanged. No new release since the 2026-08-26 entry; no
Databricks-specific changes; no example updates needed. → [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.6** released **2026-10-01**. SDK cap **unchanged**
(`databricks-sdk>=0.68.0,<0.118.0`); repo remains on **0.117.0**. Key addition: OIDC workload
identity federation (`auth_type: env-oidc` / `file-oidc`, `oidc_token_filepath`) for CI/CD
token-based auth. Bug fixes: case-insensitive `SHOW GRANTS` handling, V1 view failure
preservation, ordinary-view `ALTER` guard, Databricks tag handling on materialized/streaming
views. No impact on this repo's examples. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk v0.146.0** released **2026-10-02**. New: `environment` on
`SandboxSpec`; `table_foreign_delta_deltasharing` enum value on `SecurableKind` (catalog).
Breaking: `environment_variables_key` on `JobEnvironmentVariables` is now required. v0.146.0
exceeds the adapter cap; repo stays on **0.117.0**. Next SDK gate: whenever dbt-databricks
raises the cap past v0.146.0. → [databricks.md](databricks.md)

**Repo follow-through** — no example changes warranted. v1.12.6's OIDC auth feature and tag
fixes have no overlap with this repo's ingestion or dbt models. v0.146.0's sandbox/catalog
additions and the `JobEnvironmentVariables` breaking change have no dlt/dbt overlap. The Zerobus
append example (`ingestion/advanced/zerobus_append.py`) and the pending Unity Catalog Volume
serverless staging issue remain unchanged.

---

## 2026-10-01 — databricks-sdk v0.144.0 + v0.145.0 new; dlt and dbt unchanged

**dlt** — **1.30.0** (2026-08-11) unchanged. No new release since the 2026-08-26 entry; no
Databricks-specific changes; no example updates needed. → [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.5** (2026-09-01) unchanged. SDK cap still
`databricks-sdk>=0.68.0,<0.118.0`; repo remains on **0.117.0**. → [dbt.md](dbt.md)

**Databricks** — Two new SDK releases since the 2026-09-26 check. **databricks-sdk v0.144.0**
(2026-09-30): `ai_decide()` added to the AI Functions service; `environment_variables` field added
to `BaseRun`, `CreateJob`, and `JobSettings` (Jobs). Breaking: `command_path` on `DeploymentSpec`
and `api_secret_ref` on `SchemaRegistryConfig` are now optional. **v0.145.0** (2026-10-01):
`list_commands()` added to the `w.sandbox` service; no breaking changes. Both still exceed the
adapter cap; repo stays on **0.117.0**. Next SDK gate: whenever dbt-databricks raises the cap
past v0.145.0. → [databricks.md](databricks.md)

**Repo follow-through** — no example changes warranted. v0.144.0's AI Functions `ai_decide()` and
job environment-variable fields, and v0.145.0's sandbox `list_commands()`, have no dlt/dbt overlap.
The Zerobus append example (`ingestion/advanced/zerobus_append.py`) and the pending Unity Catalog
Volume serverless staging issue remain unchanged.

---

## 2026-09-26 — databricks-sdk v0.142.0 + v0.143.0 new; dlt and dbt unchanged

**dlt** — **1.30.0** (2026-08-11) unchanged. No new release since the 2026-08-26 entry; no
Databricks-specific changes; no example updates needed. → [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.5** (2026-09-01) unchanged. SDK cap still
`databricks-sdk>=0.68.0,<0.118.0`; repo remains on **0.117.0**. → [dbt.md](dbt.md)

**Databricks** — Two new SDK releases since the 2026-09-23 check. **databricks-sdk v0.142.0**
(2026-09-25): six new skill-management methods on `w.ai_gateway` (`create_skill`,
`delete_skill`, `finalize_skill`, `get_skill`, `list_skills`, `update_skill`). **v0.143.0**
(2026-09-26): `job_id` and `pipeline_id` fields on `MaterializedFeature` (ML); root-logger
init bug fix — `databricks.sdk.runtime` import no longer installs handlers on the root logger,
unblocking `logging.basicConfig()` in notebook and script contexts. No breaking changes in
either release. Both still exceed the adapter cap; repo stays on **0.117.0**. Next SDK gate:
whenever dbt-databricks raises the cap past v0.143.0. → [databricks.md](databricks.md)

**Repo follow-through** — no example changes warranted. v0.142.0's AI Gateway skill methods
and v0.143.0's ML feature fields / logging fix have no dlt/dbt overlap. The Zerobus append
example (`ingestion/advanced/zerobus_append.py`) and the pending Unity Catalog Volume
serverless staging issue remain unchanged.

---

## 2026-09-23 — databricks-sdk v0.141.0 new; dlt and dbt unchanged

**dlt** — **1.30.0** (2026-08-11) unchanged. No new release since the 2026-08-26 entry; no
Databricks-specific changes; no example updates needed. → [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.5** (2026-09-01) unchanged. SDK cap still
`databricks-sdk>=0.68.0,<0.118.0`; repo remains on **0.117.0**. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk v0.141.0** released **2026-09-23**. New: `databricks.sdk.service.mason`
package with workspace-level `w.mason` service; `service_credential` on
`ModelProviderServiceConfigGeminiEnterpriseProviderDirectConfig` (Serving); `secret_reference` on
`ModelProviderServiceConfigProviderSecret` (Serving). No breaking changes. v0.141.0 still exceeds
the adapter cap; repo stays on **0.117.0**. Next SDK gate: whenever dbt-databricks raises the cap
past v0.141.0. → [databricks.md](databricks.md)

**Repo follow-through** — no example changes warranted. v0.141.0's additions (Mason service,
Gemini Enterprise credential field, provider secret reference) have no dlt/dbt overlap. The Zerobus
append example (`ingestion/advanced/zerobus_append.py`) and the pending Unity Catalog Volume
serverless staging issue remain unchanged.

---

## 2026-09-19 — databricks-sdk v0.140.0 new; dlt and dbt unchanged

**dlt** — **1.30.0** (2026-08-11) unchanged. No new release since the 2026-08-26 entry; no
Databricks-specific changes; no example updates needed. → [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.5** (2026-09-01) unchanged. SDK cap still
`databricks-sdk>=0.68.0,<0.118.0`; repo remains on **0.117.0**. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk v0.140.0** released **2026-09-19**. New: MCP service
user-mapped credential CRUD methods on `w.ai_gateway`; `telemetry_export_destinations` on Apps;
`on_maintenance_complete`/`on_maintenance_start` on job email and webhook notifications;
`timezone_id` on `CronSchedule`; `group_name` on pipeline run-as; `avro_options`/`protobuf_options`
on transformer config; `tiktok_ads` and `smartsheet` ingestion sources; `agent_service` and
`skill` securable types. No breaking changes. v0.140.0 still exceeds the adapter cap; repo
stays on **0.117.0**. Next SDK gate: whenever dbt-databricks raises the cap past v0.140.0.
→ [databricks.md](databricks.md)

**Repo follow-through** — no example changes warranted. v0.140.0's additions (AI Gateway
credential management, maintenance notifications, cron timezone, Avro/Protobuf transformer
options, new securable types) have no dlt/dbt overlap. The Zerobus append example
(`ingestion/advanced/zerobus_append.py`) and the pending Unity Catalog Volume serverless
staging issue remain unchanged.

---

## 2026-09-13 — databricks-sdk v0.139.0 new; dlt and dbt unchanged

**dlt** — **1.30.0** (2026-08-11) unchanged. No new release since the 2026-09-11 entry; no
Databricks-specific changes; no example updates needed. → [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.5** (2026-09-01) unchanged. SDK cap still
`databricks-sdk>=0.68.0,<0.118.0`; repo remains on **0.117.0**. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk v0.139.0** released **2026-09-13**. New: `priority_class`
on `AiRuntimeTask` (Jobs); `gpu_8x_b300` GPU accelerator type on `ComputeSpecAcceleratorType`;
`uc_service_credential_name` on `AmazonBedrockConfig` (Serving); `excluded_scopes` on network
policy workspace API destination (Settings); `effective_workspace_label` and `workspace_label`
on `Setting` (Settings v2). No breaking changes. v0.139.0 still exceeds the adapter cap; repo
stays on **0.117.0**. Next SDK gate: whenever dbt-databricks raises the cap past v0.139.0.
→ [databricks.md](databricks.md)

**Repo follow-through** — no example changes warranted. v0.139.0's additions (AI runtime task
priority class, GPU accelerator type, Bedrock credential naming, network policy scopes, workspace
labels) have no dlt/dbt overlap. The Zerobus append example
(`ingestion/advanced/zerobus_append.py`) and the pending Unity Catalog Volume serverless staging
issue remain unchanged.

---

## 2026-09-11 — databricks-sdk v0.138.0 new; dlt and dbt unchanged

**dlt** — **1.30.0** (2026-08-11) unchanged. No new release since the 2026-09-09 entry; no
Databricks-specific changes; no example updates needed. → [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.5** (2026-09-01) unchanged. SDK cap still
`databricks-sdk>=0.68.0,<0.118.0`; repo remains on **0.117.0**. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk v0.138.0** released **2026-09-11**. New: `unity_catalog_image_path`
on `AiRuntimeTask`; `feature_view_source` on data-source types; `budget_policy_id` and `tags` on
`PublishSpec`; `development` on pipeline start updates. No breaking changes. v0.138.0 still exceeds
the adapter cap; repo stays on **0.117.0**. Next SDK gate: whenever dbt-databricks raises the cap
past v0.138.0. → [databricks.md](databricks.md)

**Repo follow-through** — no example changes warranted. v0.138.0's additions (AI runtime image path,
feature view source, pipeline development flag) have no dlt/dbt overlap. The Zerobus append
example (`ingestion/advanced/zerobus_append.py`) and the pending Unity Catalog Volume serverless
staging issue remain unchanged.

---

## 2026-09-09 — databricks-sdk v0.137.0 new; dlt and dbt unchanged

**dlt** — **1.30.0** (2026-08-11) unchanged. No new release since the 2026-08-12 entry; no
Databricks-specific changes; no example updates needed. → [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.5** (2026-09-01) unchanged. SDK cap still
`databricks-sdk>=0.68.0,<0.118.0`; repo remains on **0.117.0**. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk v0.137.0** released **2026-09-09**. New: `purge_feature_entities()`
on `w.feature_engineering`; `deny` field and `policy_type_deny` enum value on catalog policy types;
`budget_policy_id` and `tags` on ML `IngestionConfig` and `MaterializedFeature`. No breaking changes.
v0.137.0 still exceeds the adapter cap; repo stays on **0.117.0**. Next SDK gate: whenever
dbt-databricks raises the cap past v0.137.0. → [databricks.md](databricks.md)

**Repo follow-through** — no example changes warranted. v0.137.0's additions (feature engineering
purge, catalog policy deny type, ML budget/tags fields) have no dlt/dbt overlap. The Zerobus append
example (`ingestion/advanced/zerobus_append.py`) and the pending Unity Catalog Volume serverless
staging issue remain unchanged.

---

## 2026-09-07 — databricks-sdk v0.136.0 new; dlt and dbt unchanged

**dlt** — **1.30.0** (2026-08-11) unchanged. No new release since the 2026-09-04 entry; no
Databricks-specific changes; no example updates needed. → [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.5** (2026-09-01) unchanged. SDK cap still
`databricks-sdk>=0.68.0,<0.118.0`; repo remains on **0.117.0**. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk v0.136.0** released **2026-09-07**. New: `w.domains` workspace
service for domain management; ML feature-engineering additions (`entity_columns`,
`timeseries_column` on `DeltaTableSource`; `filter_condition`/`inputs` on `Feature`;
`extra_parameters`/`function_type` on `Function`; `entity_column_identifiers`/
`timeseries_column_identifier` on `KafkaSource`; `cron_schedule` on `MaterializedFeature`;
`continuous` on `TimeWindow`). No breaking changes. v0.136.0 still exceeds the adapter cap;
repo stays on **0.117.0**. Next SDK gate: whenever dbt-databricks raises the cap
past v0.136.0. → [databricks.md](databricks.md)

**Repo follow-through** — no example changes warranted. v0.136.0's additions (domains service,
ML feature-engineering fields) have no dlt/dbt overlap. The Zerobus append example
(`ingestion/advanced/zerobus_append.py`) and the pending Unity Catalog Volume serverless staging
issue remain unchanged.

---

## 2026-09-04 — databricks-sdk v0.135.0 new; prior "v1.0.0" entry corrected; dlt and dbt unchanged

**dlt** — **1.30.0** (2026-08-11) unchanged. No new release since the 2026-09-03 entry; no
Databricks-specific changes; no example updates needed. → [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.5** (2026-09-01) unchanged. SDK cap still
`databricks-sdk>=0.68.0,<0.118.0`; repo remains on **0.117.0**. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk v0.135.0** released **2026-09-04**. New: `execute_command_sync()`
for `w.sandbox`; ML scheduling `mode` on `CronSchedule`; `time_window` and `full_feature_name` for
ML feature engineering. Breaking: `first_token_timeout` removed from model-service routing config;
`request_tag_key`/`request_tag_value` removed from `RateLimit`; corresponding enum value removed.
**Correction from 2026-09-03:** that entry described a "v1.0.0" release — the tag does not exist
(HTTP 404); the content matches **v0.134.0** exactly. Both v0.134.0 and v0.135.0 exceed the
adapter cap; repo stays on **0.117.0**. Next SDK gate: whenever dbt-databricks raises the cap
past v0.135.0. → [databricks.md](databricks.md)

**Repo follow-through** — no example changes warranted. v0.135.0's additions (sandbox sync
execution, ML scheduling fields) have no dlt/dbt overlap. The Zerobus append example
(`ingestion/advanced/zerobus_append.py`) and the pending Unity Catalog Volume serverless staging
issue remain unchanged.

---

## 2026-09-03 — databricks-sdk v1.0.0 first major release; dlt and dbt-databricks unchanged

**dlt** — **1.30.0** (2026-08-11) unchanged. No new release since the 2026-09-02 entry; no
Databricks-specific changes; no example updates needed. → [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.5** (2026-09-01) unchanged. SDK cap still
`databricks-sdk>=0.68.0,<0.118.0`; repo remains on **0.117.0**. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk v1.0.0** released **2026-09-03** — the first stable major
version of the Python SDK. Breaking: `TableSpec.source_table` and `SchemaSpec.source_schema`
now optional; `disabled` removed from `InferenceTableConfig`; `owner` removed from MCP/model
service types; ML feature-engineering fields pruned; `traffic_splitting` removed from
model-service routing. New: `aifunctions` and `sandbox` workspace services,
`update_deployment()`, `genie_cancel_response()`, external IAM retrieval, and GPU/RabbitMQ/
provisioned-capacity additions across Catalog/ML/Jobs. Still out of reach: dbt-databricks 1.12.5
caps `<0.118.0` — repo stays on **0.117.0**. Next SDK gate: whenever dbt-databricks raises
the cap to v1.0.0 or beyond. → [databricks.md](databricks.md)

**Repo follow-through** — no example changes warranted. v1.0.0's new AI Functions and Sandbox
services have no dlt/dbt overlap. The Zerobus append example
(`ingestion/advanced/zerobus_append.py`) and the pending Unity Catalog Volume serverless staging
issue remain unchanged.

---

## 2026-09-02 — dbt-databricks 1.12.5 patch; dlt and SDK unchanged

**dlt** — **1.30.0** (2026-08-11) unchanged. No new release; no Databricks-specific changes;
no example updates needed. → [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.5** released **2026-09-01** — patch on top of 1.12.4.
SDK cap **unchanged** (`databricks-sdk>=0.68.0,<0.118.0`); repo remains on **0.117.0**.
Key fixes: metric view backup-and-create logic replaces broken `CREATE OR REPLACE VIEW ... WITH METRICS`
path; lazy SQL-log interpolation improvement. dbt-core upper bound raised to `<1.12.4`. No impact
on this repo — no metric views used, and the SDK gate stays the same. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk 0.133.0** (2026-08-19) unchanged. All releases above 0.117.0
still exceed the adapter's `<0.118.0` cap — repo stays on **0.117.0**. Next SDK gate: whenever
dbt-databricks raises the cap past 0.133.0. → [databricks.md](databricks.md)

**Repo follow-through** — no example changes warranted. v1.12.5's metric-view fix does not apply
(this repo's marts use standard table materializations, no metric views). The Zerobus append
example (`ingestion/advanced/zerobus_append.py`) and the pending Unity Catalog Volume serverless
staging issue remain unchanged from the 2026-08-26 entry.

---

## 2026-08-26 — SDK 0.128.0–0.133.0 new; dlt and dbt-databricks unchanged

**dlt** — **1.30.0** (2026-08-11) unchanged. No Databricks-specific changes; no example
updates needed. → [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.4** (2026-08-12) unchanged. SDK cap still
`databricks-sdk<0.118.0`; repo remains on **0.117.0**. → [dbt.md](dbt.md)

**Databricks** — Six new SDK releases since the last entry: **0.128.0** (2026-08-13) through
**0.133.0** (2026-08-19). Highlights: IAM v2 account/workspace management methods (0.128.0);
paginated group-member and workspace-assignment listing on IAM v2 (0.129.0–0.130.0); LinkedIn
Ads and Marketo connector options (0.130.0); bundle deployments `create_operation()` removed
(0.131.0); App Git-source fields and ML custom UDF (0.132.0); serving telemetry feature flags
(0.133.0). All six releases exceed the `<0.118.0` adapter cap — repo stays on **0.117.0**.
Next SDK gate: whenever dbt-databricks raises the cap past 0.133.0. → [databricks.md](databricks.md)

**Repo follow-through** — dependency drift was corrected: the lock now resolves dlt 1.30.0,
dbt-databricks 1.12.4, dbt-core 1.12.0, and the adapter-compatible SDK 0.117.0. Serverless SQL
sessions keep their warehouse-managed timezone configuration, and a per-resource Zerobus append
example now bypasses the old Volume staging path while the destination-wide dlt Zerobus
reliability issue remains open.
Next SDK gate: whenever dbt-databricks raises the cap past 0.133.0.

---

## 2026-08-12 — dlt 1.30.0 + dbt-databricks 1.12.4 + SDK 0.127.0 new

**dlt** — **1.30.0** (2026-08-11) new minor. Databricks `CREATE TABLE` is now atomic:
comments on `_dlt_*` tables are no longer created by default, removing a non-atomicity hazard.
Cross-destination joins added but Databricks is not a supported query engine for joins.
`session_timezone` is now configurable on the Databricks destination. Breaking:
`auto_abort_on_terminal_error` defaults to `False`; filesystem layout separator/extension changes.
No example updates needed. → [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.4** (2026-08-12) patch. SDK cap still
`databricks-sdk<0.118.0`; repo remains on **0.117.0**. Key fixes: SQL credential redaction
from logged SQL (security), delete+insert composite key fix (DBR < 17.1), materialized view
comment escaping. CVE fix: `databricks-sql-connector` pinned to 4.4.0, resolving 3 CVEs.
→ [dbt.md](dbt.md)

**Databricks** — **databricks-sdk 0.127.0** (2026-08-12): Jobs gain `trigger_details`/`triggers`
fields; Pipelines gain connector source config options; GCP endpoint fields added; no breaking
changes. SDK 0.126.0 (2026-08-11) already logged below. Both remain out of reach under the
`<0.118.0` adapter cap — repo stays on **0.117.0**. → [databricks.md](databricks.md)

**Watch / opportunities** — Zerobus ingestion example still a candidate once the Unity Catalog
Volume serverless staging issue (`Connection refused`) is resolved upstream. `session_timezone`
on the Databricks destination (new in dlt 1.30.0) worth a config note if timezone-sensitive
pipelines are added. Next SDK gate: whenever dbt-databricks raises the cap past 0.127.0.

---

## 2026-08-11 — SDK 0.126.0 new; dlt and dbt-databricks unchanged

**dlt** — **1.29.1** (2026-07-24) unchanged. No Databricks-specific changes; no example updates
needed. → [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.3** (2026-07-29) unchanged. SDK cap still
`databricks-sdk<0.118.0`; repo remains on **0.117.0**. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk 0.126.0** shipped **2026-08-11** (today). Highlights: Apps
gain `forward_user_access_token`; `include_value` added to `GetSecretRequest` in Catalog; Jobs
`AiRuntimeTask` gains `docker_image_url`; `gpu_xlarge_8` workload type added in Serving.
Breaking: IAMv2 `ServicePrincipal` now requires `account_sp_status` and `display_name`; `User`
requires `account_user_status`, `full_name`, and `username`; `include_browse` and `browse_only`
removed from catalog MCP/model-provider/model-service request and response types. Still out of
reach under the `<0.118.0` adapter cap — repo stays on **0.117.0**. → [databricks.md](databricks.md)

**Watch / opportunities** — Zerobus ingestion example still a candidate once the Unity Catalog
Volume serverless staging issue (`Connection refused`) is resolved upstream. `catalog_database`
in v2 `catalogs.yml` (1.12.3) worth a minimal example once `dbt-core>=1.12` is adopted. Next
SDK gate: whenever dbt-databricks raises the cap past 0.126.0.

---

## 2026-08-06 — SDK 0.124.0 + 0.125.0 new; dlt and dbt-databricks unchanged

**dlt** — **1.29.1** (2026-07-24) unchanged. No Databricks-specific changes; no example updates
needed. → [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.3** (2026-07-29) unchanged. SDK cap still
`databricks-sdk<0.118.0`; repo remains on **0.117.0**. → [dbt.md](dbt.md)

**Databricks** — Two new SDK releases. **databricks-sdk 0.124.0** (2026-08-04): explicit IAM
ID fields (`group_id`, `service_principal_id`, `user_id`) replace `internal_id`; credential
fields pruned from model provider configs (Amazon Bedrock, Azure OpenAI, Microsoft Foundry);
`mode` on pipeline update operations; `kinesis_stream_config` for ML streaming. Breaking: `state`
type changed from enum to string in `bundledeployments.Operation` and `bundledeployments.Resource`;
`internal_id` removed from all IAM types. **databricks-sdk 0.125.0** (2026-08-05): billing
alert/budget scope controls (`principal_overrides`, `scope_type`, `resource_type`, new `block_usage`
enum); `netsuite` connection type; `PolicyInfo.grant`; `Transformer.input_column` /
`output_column` in Pipelines; no breaking changes. Both remain out of reach under the `<0.118.0`
adapter cap — repo stays on **0.117.0**. → [databricks.md](databricks.md)

**Watch / opportunities** — Zerobus ingestion example still a candidate once the Unity Catalog
Volume serverless staging issue (`Connection refused`) is resolved upstream. `catalog_database`
in v2 `catalogs.yml` (1.12.3) worth a minimal example once `dbt-core>=1.12` is adopted. Next
SDK gate: whenever dbt-databricks raises the cap past 0.125.0.

---

## 2026-07-31 — SDK 0.123.0 new; dlt and dbt-databricks unchanged

**dlt** — **1.29.1** (2026-07-24) unchanged. No Databricks-specific changes; no example updates
needed. → [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.3** (2026-07-29) unchanged. SDK cap still
`databricks-sdk<0.118.0`; repo remains on **0.117.0**. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk 0.123.0** shipped **2026-07-30** (new since yesterday's check).
Highlights: new `w.ai_gateway` workspace-level service, `update_operation()` for bundle
deployments, `patch_telemetry_config()` for serving endpoints, `dependency_mode` on compute
clusters, and `parameters` on SQL alerts. Breaking: `create_deployment()` argument order changed;
`deployment_id` removed from `CreateDeploymentRequest`; `lifetime` removed from `TimeWindow`.
Still out of reach under the `<0.118.0` adapter cap — repo stays on **0.117.0**.
→ [databricks.md](databricks.md)

**Watch / opportunities** — Zerobus ingestion example still a candidate once the Unity Catalog
Volume serverless staging issue (`Connection refused`) is resolved upstream. `catalog_database`
in v2 `catalogs.yml` (1.12.3) worth a minimal example once `dbt-core>=1.12` is adopted. Next
SDK gate: whenever dbt-databricks raises the cap past 0.123.0.

---

## 2026-07-30 — dbt-databricks 1.12.3 patch; dlt and SDK unchanged

**dlt** — **1.29.1** (2026-07-24) unchanged. No Databricks-specific changes; no example updates
needed. → [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.3** released **2026-07-29** — patch on top of 1.12.2. SDK cap
unchanged (`<0.118.0`); repo remains on **0.117.0**. Key fixes: race condition in lazy SDK init,
streaming table tag diffing, `--full-refresh` view no-op bug, non-ASCII column names in incremental
strategies, and Managed Iceberg Python model failure. New: `catalog_database` in v2 `catalogs.yml`
(requires `dbt-core>=1.12` — informational for this repo; no `catalogs.yml` exists yet).
→ [dbt.md](dbt.md)

**Databricks** — **databricks-sdk 0.122.0** (2026-07-21) unchanged. Still out of reach under the
`<0.118.0` adapter cap — repo stays on **0.117.0**. → [databricks.md](databricks.md)

**Watch / opportunities** — Zerobus ingestion example still a candidate once the Unity Catalog
Volume serverless staging issue (`Connection refused`) is resolved upstream. `catalog_database` in
v2 `catalogs.yml` (1.12.3) worth a minimal example once `dbt-core>=1.12` is adopted. Next SDK
gate: whenever dbt-databricks raises the cap past 0.122.0.

---

## 2026-07-25 — dlt 1.29.1 patch; dbt-databricks and SDK unchanged

**dlt** — **1.29.1** (2026-07-24) new patch on top of 1.29.0. No Databricks-specific destination
changes; no example updates needed. → [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.2** (2026-07-09) unchanged. SDK cap is `<0.118.0`; repo resolves
to **0.117.0**. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk 0.122.0** (2026-07-21) unchanged. Still out of reach under the
`<0.118.0` adapter cap — repo stays on **0.117.0**. → [databricks.md](databricks.md)

**Watch / opportunities** — Zerobus ingestion example still a candidate once the Unity Catalog
Volume serverless staging issue (`Connection refused`) is resolved upstream. Next SDK gate:
whenever dbt-databricks raises the cap past 0.122.0.

---

## 2026-07-22 — SDK 0.122.0 new; dlt and dbt-databricks unchanged

**dlt** — **1.29.0** (2026-07-13) unchanged. No Databricks-specific changes; no example updates
needed. → [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.2** (2026-07-09) unchanged. SDK cap is `<0.118.0`; repo resolves
to **0.117.0**. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk 0.122.0** shipped **2026-07-21** (new since 2026-07-18 check).
Highlights: clean room task-run listing, Postgres CDF config methods (6 new), pipeline connectors
for Reddit/Google Ads/TikTok, Jobs performance-target field, Azure capacity reservation for
instance pools. Breaking: `internal_id` type changed to string on Group/ServicePrincipal/User;
`AiRuntimeTask.code_source_path` removed; `TimeWindow.long_rolling` removed. Still out of reach
under the `<0.118.0` adapter cap — repo stays on **0.117.0**. → [databricks.md](databricks.md)

**Watch / opportunities** — Zerobus ingestion example still a candidate once the Unity Catalog
Volume serverless staging issue (`Connection refused`) is resolved upstream. Next SDK gate:
whenever dbt-databricks raises the cap past 0.122.0.

---

## 2026-07-18 — SDK 0.121.0 new; dlt and dbt-databricks unchanged

**dlt** — **1.29.0** (2026-07-13) unchanged. No Databricks-specific changes; no example updates
needed. → [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.2** (2026-07-09) unchanged. SDK cap is `<0.118.0`; repo resolves
to **0.117.0**. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk 0.121.0** shipped **2026-07-17** (new since 2026-07-15 check).
Highlights: workspace-level grants methods added; API enhancements across jobs, ML, and serving
services. Breaking changes: `include_browse` removed from secret operations; several ML aggregation
function fields removed. Still out of reach under the `<0.118.0` adapter cap — repo stays on
**0.117.0**. → [databricks.md](databricks.md)

**Watch / opportunities** — Zerobus ingestion example still a candidate once the Unity Catalog
Volume serverless staging issue (`Connection refused`) is resolved upstream. Next SDK gate: whenever
dbt-databricks raises the cap past 0.121.0.

---

## 2026-07-15 — dlt 1.29.0 new minor; dbt-databricks and SDK unchanged

**dlt** — **1.29.0** released **2026-07-13** (first minor since 1.28.x). No Databricks-specific
changes. New cross-tool features: ClickHouse staging-optimized replace, AWS Secret Manager
provider, explicit `Relation.join()` API with cross-destination `can_join_with` rules, and an
Arrow type-promotion flush-batch fix. No example updates needed. → [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.2** (2026-07-09) unchanged. SDK cap is `<0.118.0`; repo
resolves to **0.117.0**. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk 0.120.0** (2026-07-02) unchanged. Under the `<0.118.0` cap,
**0.117.0** remains the highest reachable version. → [databricks.md](databricks.md)

**Watch / opportunities** — dlt 1.29.0's `Relation.join()` + `physical_location()` accessor is
worth watching as a future cross-schema Unity Catalog query example. Zerobus ingestion example
still a candidate once the Unity Catalog Volume serverless staging issue (`Connection refused`) is
resolved upstream. Next SDK gate: whenever dbt-databricks raises the cap past 0.120.0.

---

## 2026-07-14 — dlt 1.29.0 minor release; dbt-databricks and SDK unchanged

**dlt** — **1.29.0** released **2026-07-13**. No Databricks-specific changes. New in other
destinations/capabilities: ClickHouse atomic-swap replace (`staging-optimized` strategy), AWS
Secret Manager config provider, Relations API explicit joins (`Relation.join()`) with
`physical_location()` and cross-destination `can_join_with` compatibility checks, BigQuery
atomic replace (opt-in), DuckDB as SQLAlchemy destination, configurable Parquet compression.
No example updates needed for this repo. → [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.2** (2026-07-09) unchanged. SDK cap is `<0.118.0`; repo
resolves to 0.117.0. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk 0.120.0** (2026-07-02) unchanged. Under the `<0.118.0` cap,
0.117.0 remains the highest reachable version. SDP / platform release notes returned HTTP 403
again this run — no new Lakeflow/SDP entries confirmed. → [databricks.md](databricks.md)

**Watch / opportunities** — Relations API `Relation.join()` (dlt 1.29.0) is a future candidate
for a cross-pipeline dataset-join example; needs design thought on cross-destination semantics
before implementing. Zerobus ingestion example still a candidate once the Unity Catalog Volume
serverless staging issue (`Connection refused`) is resolved upstream. Next SDK gate: whenever
dbt-databricks raises the cap past 0.120.0.

---

## 2026-07-11 — dlt 1.28.2 maintenance patch; dbt-databricks and SDK tip unchanged

**dlt** — **1.28.2** released **2026-07-10** (missed in yesterday's radar). Maintenance only:
loosens the `dlthub-client` upper-version cap so the 1.28.x branch can work with future client
releases without a new dlt minor. No Databricks-specific changes; no example updates needed.
→ [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.2** (2026-07-09) unchanged. SDK cap is now `<0.118.0`; repo
resolves to 0.117.0 after upgrading. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk 0.120.0** (2026-07-02) unchanged. Under the `<0.118.0` cap,
0.117.0 remains the highest reachable version. SDP / platform release notes returned HTTP 403
again this run — no new Lakeflow/SDP entries confirmed. → [databricks.md](databricks.md)

**Watch / opportunities** — Zerobus ingestion example still a candidate once the Unity Catalog
Volume serverless staging issue (`Connection refused`) is resolved upstream. Next SDK gate:
whenever dbt-databricks raises the cap past 0.120.0 to reach the 0.120.0 tip.

---

## 2026-07-10 — dbt-databricks 1.12.2 unlocks SDK to 0.117.0; dlt and SDK tip unchanged

**dlt** — **1.28.1** still latest (no change since 2026-06-19). No Databricks-specific fixes or example updates needed. → [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.2** released **2026-07-09** — the gating release. Adapter's `databricks-sdk` upper cap raised from `<0.105.0` → `<0.118.0`. After upgrading and re-locking, the repo environment moves from SDK **0.104.0 → 0.117.0** (the highest version satisfying the new cap). Also ships: `skip_optimize` model config, Rust kernel backend (`use_kernel: true`), catalogs.yml v2, Spark Connect WorkspaceClient fix, and a constraint-drop bugfix for incremental runs. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk 0.120.0** (2026-07-02) is still the latest release. Under the new `<0.118.0` cap, 0.117.0 is the highest reachable version — 3 minor releases below the tip. SDP / platform release notes returned HTTP 403 again this run. → [databricks.md](databricks.md)

**Watch / opportunities** — Upgrade path is now open: `uv sync` against dbt-databricks 1.12.2 resolves SDK to 0.117.0. Zerobus ingestion path still a candidate example once the Unity Catalog Volume serverless staging issue (`Connection refused`) is resolved upstream. Next gate: whenever dbt-databricks raises the cap past 0.120.0 to reach the current SDK tip.

---

## 2026-07-03 — SDK 0.120.0 released; dlt and dbt-databricks unchanged

**dlt** — **1.28.1** still latest (no change since 2026-06-19). No Databricks-specific fixes or example updates needed. → [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.1** (2026-06-10) still latest. SDK cap (`databricks-sdk<0.105.0`) unchanged — this remains the gate on every SDK upgrade. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk 0.120.0** shipped **2026-07-02**. Key additions: `sql_condition` job triggers, `full_name` for IAM User (breaking: `name` field removed), Genie visualization APIs, `telemetry_config` for serving endpoints, PostgreSQL service extensions. Still out of reach for this repo: adapter pins `<0.105.0`, environment stays on **0.104.0**. SDP / platform release notes returned HTTP 403 again — no new Lakeflow entries confirmed. → [databricks.md](databricks.md)

**Watch / opportunities** — dbt-databricks release remains the gate on every SDK upgrade. Zerobus ingestion path (dlt 1.27+) still a candidate for a focused example once the Unity Catalog Volume serverless staging issue (`Connection refused`) is resolved upstream.

---

## 2026-06-25 — SDK 0.119.0 new; dlt FK bug fixed in data_contracts.py example

**dlt** — **1.28.1** still latest (no new release). Retroactive finding from 1.28.0 (PR #4011,
missed in prior checks): the Databricks destination now emits FK constraints **only when
`create_indexes=True`** (default is `False`). The `ingestion/advanced/data_contracts.py` example
was silently skipping the FK it described — fixed by switching to an explicit
`dlt.destinations.databricks(create_indexes=True)` call. → [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.1** (2026-06-10) unchanged. Adapter cap
(`databricks-sdk<0.105.0`) still holds. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk 0.119.0** shipped **2026-06-24** (new since 2026-06-20 check).
Still out of reach: adapter pins `<0.105.0`, repo stays on **0.104.0**. SDP / platform release
notes returned HTTP 403 this run — no new Lakeflow entries confirmed. → [databricks.md](databricks.md)

**Watch / opportunities** — dbt-databricks release remains the gate on every SDK upgrade. Zerobus
ingestion path (dlt 1.27+) still candidate for a focused example once the serverless staging issue
(`Connection refused` to Unity Catalog Volume) is resolved upstream.

---

## 2026-06-20 — release-check refresh: dlt 1.28.1 patch; dbt and SDK unchanged

**dlt** — **1.28.1** released **2026-06-19** (patch on 1.28.0). Changes are housekeeping: Python 3.9
dropped (irrelevant — this repo requires ≥3.12), a dataset-browser UX tweak, connectorx temporal
precision fix, ISO week cursor fix, and a PostgreSQL NULL-char cleanup. No Databricks-specific
changes; no example updates needed. → [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.1** (2026-06-10) remains latest. No change.
Adapter cap (`databricks-sdk<0.105.0`) still holds. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk 0.118.0** (2026-06-18) remains latest. No change. The repo stays on
**0.104.0** because of the adapter pin. Databricks and dbt platform blogs were unreachable (403)
during this run; no new SDP/platform notes confirmed. → [databricks.md](databricks.md)

**Watch / opportunities** — dbt-databricks release remains the gate on every SDK upgrade. dlt 1.28.x
Databricks staging issue (Volume + serverless `Connection refused`) still open; retest on 1.28.1
refreshable-credentials fix before filing upstream.

---

## 2026-06-18 — release-check refresh: only the Databricks SDK moved

**dlt** — **1.28.0** (2026-06-15) is still latest; no change for the repo. Two Databricks-relevant
details surfaced on a closer read: 1.28.0's *refreshable* default credentials may mitigate
`ExpiredToken`-class staging failures (retest before filing upstream), and 1.27.0's **Zerobus** insert
API (`databricks_adapter`) is an alternative to the current Spark landing fallback. → [dlt.md](dlt.md)

**dbt** — **dbt-databricks 1.12.1** (2026-06-10) is still latest. Flag for this repo: 1.12.1 made
column-level constraints require `contract.enforced: true` explicitly. Runtime correlation IDs
(`job_id`/`job_run_id`/`task_run_id`) pair well with the task run-output CLI pattern. → [dbt.md](dbt.md)

**Databricks** — **databricks-sdk 0.118.0** shipped **today (2026-06-18)**; 0.117.0 landed 2026-06-11.
Both remain out of reach: `dbt-databricks 1.12.1` pins `databricks-sdk<0.105.0`, so the repo stays on
**0.104.0** until the adapter relaxes the cap. No new SDP/platform notes since 2026-06-17.
→ [databricks.md](databricks.md)

**Watch / opportunities** — track dbt-databricks releases for the SDK cap bump (the gate on every SDK
update); retest the dlt Databricks staging failure on 1.28.0's refreshable creds before opening the
upstream issue.

---

## 2026-06-17 — live Databricks bundle run green + upstream findings

**Outcome** — the dev Databricks Asset Bundle now runs end-to-end successfully: Spark Python ingest
lands `workspace.raw.rest_posts` and `workspace.raw.rest_comments`, then the Databricks dbt task
builds the analytics models. → [databricks.md](databricks.md)

**dlt** — live serverless testing exposed two upstream-worthy issues: Databricks' built-in Delta Live
Tables import hook can collide with dlthub `dlt`, and dlt's Databricks destination failed during
Unity Catalog Volume staging to `_dlt_staging_load_volume`. The repo uses a Spark landing fallback
for the serverless demo while preserving the dlt path. → [dlt.md](dlt.md)

**dbt** — dbt task logs made the remaining failures straightforward: the fallback loader had to match
dlt's raw contract (`user_id`, `post_id`, `_dlt_load_id`) before staging models and incremental marts
could build. → [dbt.md](dbt.md)

**Codex workflow** — added a personal `databricks-cli-debug` skill to make future Databricks CLI
log triage repeatable, including parent-run/task-run handling and upstream evidence capture.

**Watch / opportunities** — prepare sanitized upstream issues/docs PRs for dlt Databricks serverless
staging, dlt/DLT import-hook collision, Databricks CLI run-output docs, and dbt raw-contract examples.

---

## 2026-06-17 — dependency and bundle validation refresh

**dlt (dlthub)** — latest PyPI/GitHub release is **1.28.0** (released 2026-06-15). The repo's
dependency range and lockfile already resolve to this line, so no code change was needed. → [dlt.md](dlt.md)

**dbt** — `dbt-databricks` has moved to **1.12.1** in the June 2026 compatible track while this repo
still runs with classic dbt Core **1.11.11** locally. The project parses cleanly on the resolved
adapter, and the update note now replaces the older "~1.11.x" wording. → [dbt.md](dbt.md)

**Databricks** — Asset Bundle validation caught a current CLI rule: `workspace.host` is auth
configuration and cannot use `${var...}` interpolation. The bundle now expects `DATABRICKS_HOST` or
a configured CLI profile. `databricks-sdk` **0.117.0** is available, but `dbt-databricks 1.12.1`
currently caps the SDK below `0.105.0`, so the repo remains on **0.104.0**. → [databricks.md](databricks.md)

**Watch / opportunities** — Add a lightweight CI bundle-validate step once repository secrets for
`DATABRICKS_HOST` and auth are available; otherwise keep validation documented as a local/pre-deploy
check.

---

## 2026-06-16 — initial seed

**dlt (dlthub)** — Databricks destination is mature: Unity Catalog integration, **Delta (default) +
Iceberg** via `table_format`, PRIMARY/FOREIGN KEY constraints from `primary_key`/`references` hints,
full state sync, and **zero-config** runs inside Databricks notebooks. → [dlt.md](dlt.md)

**dbt** — `dbt-databricks` ~**1.11.x**. The new Rust **Fusion** engine supports Databricks in **beta**;
new dbt Cloud environments provision on a Fusion release track by default. Fusion ignores user-set
threads on Databricks and auto-optimizes parallelism. → [dbt.md](dbt.md)

**Databricks** — **DLT (Delta Live Tables) was renamed to Lakeflow Spark Declarative Pipelines (SDP)**;
existing code runs unchanged. Jan–Feb 2026 SDP additions: **type widening** for Delta (no full reset),
**data-quality expectations stored in Unity Catalog**, **queued execution mode**, and **new flow
syntax** for streaming tables. → [databricks.md](databricks.md)

**Watch / opportunities** — Iceberg-on-UC + dlt is an area worth a hands-on writeup; potential upstream
example contribution to dlt or dbt-databricks docs. (See updates/README.md.)
