# Databricks (Lakeflow / Unity Catalog) — update log

Newest on top. Each entry dated + sourced.

---

## 2026-12-28 — databricks-sdk 0.180.0 available; repo stays on 0.157.0

- **v0.180.0** (2026-12-22): adds `compute_type` / `effective_compute_type` on `apps.App`, Power BI
  incremental-refresh fields on `jobs.PowerBiTable` / `jobs.PowerBiTask`, and
  `disable_domain_creation` on `RestrictWorkspaceAdminsMessage`. Breaking: the `finalizing` enum value
  was removed from `aifunctions.BatchStatus`.
- **Not adopted.** dbt-databricks 1.13.2 (still the latest) requires `databricks-sdk<0.158.0`, so the
  lock stays at **0.157.0**.

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.180.0
- https://pypi.org/pypi/dbt-databricks/json

---

## 2026-12-21 — databricks-sdk 0.179.0 available; repo stays on 0.157.0

- **v0.179.0** (2026-12-21), after 0.177.0 (2026-12-16) and 0.178.0 (2026-12-17): adds a `knowledge`
  service (`w.knowledge`). Breaking: the `state` field on `AssetGlobalDistributionStatus` and
  `ProviderShareAssetGlobalDistributionStatus` now uses a new dataclass type. Fixes OAuth M2M and Azure
  client-secret auth to pick up a rotated secret (one retry after `invalid_client`).
- **Not adopted.** dbt-databricks 1.13.2 still requires `databricks-sdk<0.158.0`, so the lock stays
  at **0.157.0**.

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.179.0
- https://raw.githubusercontent.com/databricks/dbt-databricks/v1.13.2/pyproject.toml

---

## 2026-12-14 — databricks-sdk v0.174.0–v0.176.0 available; repo stays on 0.157.0

- **v0.174.0** (2026-12-09): adds `can_edit` permission level for jobs and pipelines. Breaking:
  `step` removed from `SawtoothWindow`. Values with a trailing newline are now rejected in
  user-agent strings, `SemVer.parse()` and retry delays.
- **v0.175.0** (2026-12-10): adds `workspace_files_v2` service. Fixes `files.download`,
  `download_to` and large uploads on SPOG hostnames.
- **v0.176.0** (2026-12-14): adds `list_graph_elements()` for pipelines and Adobe Analytics
  pipeline options. Breaking: `slack` removed from Lakewatch `ExportConfig`. Data-plane token
  exchanges now retry on 429/503.
- **Not adopted.** SDK 0.176.0 is available. dbt-databricks 1.13.1 requires `databricks-sdk<0.158.0`
  and no newer adapter exists, so the lock stays at **0.157.0**.
- dlt 1.33.0 and dbt-databricks 1.13.1 remain the latest releases. No example change warranted.

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.176.0
- https://pypi.org/pypi/dbt-databricks/json

---

## 2026-11-16 — databricks-sdk v0.165.0 + v0.166.0 + v0.167.0 new; no repo change

- **databricks-sdk v0.165.0** shipped **2026-11-11**:
  - **New:** `pt_term` added to `serving.PtServedModel`.
  - **Breaking:** `custom_content_pack_path` and `custom_presets_path` removed from
    `lakewatch.CommonConfig`.

- **databricks-sdk v0.166.0** shipped **2026-11-12**:
  - **New:** `w.assume_group` workspace service for group-impersonation operations.
  - **New:** `effective_resources` added to `apps.App`.
  - **Breaking:** `output_ref` on `aifunctions.Batch` is now required.
  - **Breaking:** `continuous` removed from `lakewatch.RuleSchedule`.
  - **Breaking:** `expired` enum value removed from `aifunctions.BatchStatus`.
  - **Bug fix:** `WorkspaceClient.files` now sends the SDK User-Agent on Files API requests
    (endpoint discovery, multipart complete/abort, Files API 3.0 transfers).

- **databricks-sdk v0.167.0** shipped **2026-11-16**:
  - **New:** `http_adapter` config option for custom HTTP transports (mutual TLS; applies to
    API and discovery requests).
  - **New:** `statementexecutionv2` package and `w.statement_execution_v2` workspace service
    (new SQL execution API).
  - **New:** Three `w.apps` deployment scan methods: get, list, and update scan findings.
  - **New:** Scan fields on `AppDeployment` (omitted-count lower-bound flag, omitted-findings
    count, scan status).
  - **New:** `image_uri` on compute `Environment`.
  - **New:** `iceberg_table_source` on ML `DataSource`.
  - **New:** `testing` mode on pipeline clone, create, edit, and spec types; `test_only` and
    `test_options` on `StartUpdate`; `test_only` on `UpdateInfo`.
  - **New:** `overwrite` on sandbox `UploadFileRequest`.
  - **New:** `day` value on billing `AlertConfigurationTimePeriod`.

- **No repo change:** `dbt-databricks 1.13.0` still pins `databricks-sdk<0.118.0`; all three
  releases exceed the cap. Repo stays on **0.117.0**. Next gate: whenever dbt-databricks raises
  the cap past v0.167.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently returned HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.165.0
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.166.0
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.167.0
- https://raw.githubusercontent.com/databricks/databricks-sdk-py/main/CHANGELOG.md

---

## 2026-11-11 — databricks-sdk v0.164.0 new; no repo change

- **databricks-sdk v0.164.0** shipped **2026-11-10**:
  - **New fields:** `output_type_text` added to `ml.Feature`; `service_principal` added to
    `postgres.CdfConfig`; `group_name` added to `postgres.GenerateDatabaseCredentialRequest`.
  - **Breaking:** `notebook_content` on `cleanrooms.CleanRoomAssetNotebook` is now optional
    (field relaxation — previously required).
  - No new services or methods beyond these field-level changes.
- **No repo change:** `dbt-databricks 1.13.0` still pins `databricks-sdk<0.118.0`; v0.164.0
  exceeds the cap. Repo stays on **0.117.0**. Next gate: whenever dbt-databricks raises the
  cap past v0.164.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently returned HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.164.0
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-11-09 — databricks-sdk v0.163.0 new; no repo change

- **databricks-sdk v0.163.0** shipped **2026-11-09**:
  - **Files client:** Experimental files-endpoints option is now **on by default**. `WorkspaceClient.files` follows the transfer-endpoint list the workspace advertises; set the option to `False` on `Config` before constructing the client to keep the built-in order. Cannot be passed to `Config.__init__`.
  - **New packages / services:** `softwareartifacts` package; `w.serverless_compute_service` and `w.software_artifacts` workspace-level services.
  - **Feature engineering:** `trigger_materialization_set()` added to `w.feature_engineering`.
  - **Postgres:** 11 new migration/assessment methods — `acknowledge_assessment_warnings()`, `assess_migration()`, `create_migration()`, `delete_migration()`, `get_assessment()`, `get_migration()`, `list_assessments()`, `list_migrations()`, `start_migration()`, `undelete_migration()`, `update_migration()`.
  - **New fields:** `aisearch.EndpointScalingInfo` and `vectorsearch.EndpointScalingInfo` gain five scaling-info fields each; `jobs.ResolvedValuesAiFunctionTaskResolvedValues` gains `delta_table`; `ml.CronSchedule` and `ml.TableTrigger` gain `paused`; `ml.MaterializedFeature` gains `external_trigger`; `settingsv2.Setting` gains `effective_workspace_dashboard_theme` and `workspace_dashboard_theme`.
  - **Breaking:** `warehouse_id` on `lakewatch.Datasource` is no longer required.
  - **Bug fix:** `POST` requests are no longer retried after a read timeout (the server may have already processed them); connect-timeout and other-method retries unchanged.
- **No repo change:** `dbt-databricks 1.13.0` still pins `databricks-sdk<0.118.0`; v0.163.0 exceeds the cap. Repo stays on **0.117.0**. Next gate: whenever dbt-databricks raises the cap past v0.163.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently returned HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.163.0
- https://raw.githubusercontent.com/databricks/databricks-sdk-py/main/CHANGELOG.md
- https://pypi.org/pypi/databricks-sdk/0.163.0/json

---

## 2026-11-05 — databricks-sdk v0.162.0 new; no repo change

- **databricks-sdk v0.162.0** shipped **2026-11-05**:
  - `undrop_metastore_by_id()` added to the workspace-level `w.metastores` service.
  - No other changes. No breaking changes.
- **No repo change:** `dbt-databricks 1.13.0` still pins `databricks-sdk<0.118.0`;
  v0.162.0 exceeds the cap. Repo stays on **0.117.0**. Next gate: whenever
  dbt-databricks raises the cap past v0.162.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently
  returned HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.162.0
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-11-04 — databricks-sdk v0.160.0 + v0.161.0 new; no repo change

- **databricks-sdk v0.160.0** shipped **2026-11-03**:
  - `view_name` field added to `IngestionDestination`.
  - `notifications` field added to `MaterializationSet`.
  - No breaking changes.
- **databricks-sdk v0.161.0** shipped **2026-11-04**:
  - **Files transfers:** `WorkspaceClient.files` retries failed transfers on the next endpoint
    (presigned URLs → Files API) if no data was committed yet; `download_to` writes through a
    temp file so failed downloads leave no partial file.
  - **Experimental options:** `experimental_files_ext_enable_endpoints_api` makes the Files
    client follow the endpoint list the workspace advertises;
    `experimental_files_ext_enable_storage_proxy` is deprecated (no effect).
  - **New services:** `lakewatch` package and `w.lakewatch` workspace service; batch methods
    added to `w.ai_functions`; feature spec methods added to `w.feature_engineering`.
  - **Breaking:** `critical` value removed from `AiRuntimeTaskPriorityClass`.
- **No repo change:** `dbt-databricks 1.13.0` still pins `databricks-sdk<0.118.0`; both
  releases exceed the cap. Repo stays on **0.117.0**. Next gate: whenever dbt-databricks raises
  the cap past v0.161.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently returned
  HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.160.0
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.161.0
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-11-02 — databricks-sdk v0.159.0 new; no repo change

- **databricks-sdk v0.159.0** shipped **2026-11-02**:
  - **New packages:** `computemigrations` and `genieagents` — with new workspace services
    `w.compute_migrations` and `w.genie_agents`.
  - **Sandbox:** gains file upload and download methods.
  - **Network connectivity:** gains an `update` method.
  - **Jobs:** job completion triggers and AI function tasks added across several job types.
  - **Breaking (IAM v2):** `parent` and `name` fields added to many IAM v2 requests and
    models; several `account_id`, `workspace_id`, and numeric ID fields removed; method
    argument order and paths changed for `account_iam_v2` and `workspace_iam_v2` services.
- **No repo change:** `dbt-databricks 1.13.0` still pins `databricks-sdk<0.118.0`;
  v0.159.0 exceeds the cap. Repo stays on **0.117.0**. Next gate: whenever
  dbt-databricks raises the cap past v0.159.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently
  returned HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.159.0
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-10-31: serverless Volume staging failure reproduced; Files API path verified

- A serverless Python job reproduced SQL connector `PUT` failing with connection refused at
  `us-east-2.storage.cloud.databricks.com`, with SDK 0.117.0 and SQL connector 4.4.0.
- From the same task, SDK Files API upload, exact-byte download and `COPY INTO` row verification
  succeeded. The temporary schema and workspace file were removed.
- Added `orchestration/probe_volume_upload.py` and a [reproduction guide](../docs/serverless-volume-upload.md).
  This supplies local evidence for dlt #4606; a supported upload option or extension hook is
  still needed before replacing the Asset Bundle's Spark landing fallback.

Sources:
- https://github.com/dlt-hub/dlt/issues/4606

---

## 2026-10-29 — databricks-sdk v0.158.0 new; no repo change

- **databricks-sdk v0.158.0** shipped **2026-10-29**:
  - **New methods — `a.budgets`:** `get_budget_spend_status()` and
    `list_budget_spend_statuses()` — account-level methods to query current
    spend status against configured budget policies.
  - **Bug fixes (parallel file downloads):** `WorkspaceClient.files.download_to`
    with `use_parallel=True` now correctly fetches byte ranges from presigned URLs
    or the storage proxy for files above the parallel threshold (was incorrectly
    falling back to the Files API). Failed ranges now raise after another range
    succeeds. Expired GCP presigned URLs are refreshed (aligning with AWS/Azure
    behavior). Filenames containing `#`, `?`, or `%` no longer request the wrong
    Files API path.
  - **Bug fix (CLI auth):** Databricks CLI auth no longer wrongly rejects small
    wrapper scripts or version-manager shims as the legacy Python CLI — only the
    pip-installed entry point is rejected.
  - **No breaking changes.**
- **No repo change:** `dbt-databricks 1.12.8` still pins `databricks-sdk<0.118.0`;
  v0.158.0 exceeds the cap. Repo stays on **0.117.0**. Next gate: whenever
  dbt-databricks raises the cap past v0.158.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently
  returned HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.158.0
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-10-26 — databricks-sdk v0.157.0 new; no repo change

- **databricks-sdk v0.157.0** shipped **2026-10-24**:
  - **New methods — `w.agent_kit`:** eight permission-management methods:
    `get_memory_store_permission()`, `get_session_store_permission()`,
    `grant_memory_store_permission()`, `grant_session_store_permission()`,
    `list_memory_store_permissions()`, `list_session_store_permissions()`,
    `revoke_memory_store_permission()`, `revoke_session_store_permission()`.
  - **New methods — `w.feature_engineering`:** four materialization-set methods:
    `create_materialization_set()`, `delete_materialization_set()`,
    `get_materialization_set()`, `update_materialization_set()`.
  - **New fields:** `notification_settings` on `dataquality.AnomalyDetectionConfig`;
    `destination_ids` and `destination_user_ids` on `dataquality.NotificationDestination`;
    `on_unhealthy_table` on `dataquality.NotificationSettings`;
    `file_output` on `jobs.SqlOutput`;
    `materialization_set_id` on `ml.MaterializedFeature`;
    `delete_rows` on `ml.PurgeFeatureEntitiesRequest`;
    `full_refresh_selection_by_path` and `refresh_selection_by_path` on
    `pipelines.StartUpdate` and `pipelines.UpdateInfo`;
    `metadata` on `sandbox.Sandbox`.
  - **Security:** requires `certifi>=2026.10.19` for an updated CA trust bundle.
  - No breaking changes.
- **No repo change:** `dbt-databricks 1.12.8` still pins `databricks-sdk<0.118.0`; v0.157.0
  exceeds the cap. Repo stays on **0.117.0**. Next gate: whenever dbt-databricks raises the
  cap past v0.157.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently returned HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.157.0
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-10-22 — databricks-sdk v0.156.0 new; no repo change

- **databricks-sdk v0.156.0** shipped **2026-10-22**:
  - **New methods:** `start_endpoint()` and `stop_endpoint()` on the vector-search
    `w.vector_search_endpoints` workspace service.
  - **New field:** `include_external_spend` on billing budget configurations.
  - **New states:** `starting` and `stopping` added to AI Search and Vector Search endpoint
    state enums.
  - **New ingestion source:** `onedrive` added as a pipeline ingestion connector source type.
  - No breaking changes.
- **No repo change:** `dbt-databricks 1.12.7` still pins `databricks-sdk<0.118.0`; v0.156.0
  exceeds the cap. Repo stays on **0.117.0**. Next gate: whenever dbt-databricks raises the
  cap past v0.156.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently returned HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.156.0
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-10-21 — databricks-sdk v0.155.0 new; no repo change

- **databricks-sdk v0.155.0** shipped **2026-10-21**:
  - **New fields:** `customer_version_label`, `max_dbu`, and `cluster_size_multiplier` added to
    SQL warehouse create/edit/get request and response types.
  - **Breaking:** `replication_config` removed from `sharing.CreateShare` and `sharing.ShareInfo`
    (this field was added in v0.153.0 and has been reverted).
- **No repo change:** `dbt-databricks 1.12.7` still pins `databricks-sdk<0.118.0`; v0.155.0
  exceeds the cap. Repo stays on **0.117.0**. Next gate: whenever dbt-databricks raises the
  cap past v0.155.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently returned HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.155.0
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-10-19 — databricks-sdk v0.154.0 new; no repo change

- **databricks-sdk v0.154.0** shipped **2026-10-19**:
  - **New methods:** `create_directory()`, `delete_path()`, `get_metadata()`,
    `list_directory_contents()`, and `rename_path()` on the workspace-level `w.sandbox` service.
  - **New fields (Catalog):** `secrets` on `ConnectionInfo`, `CreateConnection`, and
    `UpdateConnection`; `governed_tags` on `PolicyInfo`.
  - **New fields (Disaster recovery):** `has_replication_point_blocking_errors` and
    `initial_replication_progress` on `FailoverGroup`.
  - **New fields (Jobs):** `duration_target` on `BaseRun`, `CreateJob`, `JobSettings`,
    `RepairRun`, `Run`, `RunNow`, and `SubmitRun`.
  - No breaking changes.
- **No repo change:** `dbt-databricks 1.12.7` still pins `databricks-sdk<0.118.0`; v0.154.0
  exceeds the cap. Repo stays on **0.117.0**. Next gate: whenever dbt-databricks raises the
  cap past v0.154.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently returned HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.154.0
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-10-16 — databricks-sdk v0.153.0 new; no repo change

- **databricks-sdk v0.153.0** shipped **2026-10-15**:
  - **New:** `create_issue()`, `get_issue()`, `search_issues()`, and `update_issue()` on the
    workspace-level `w.experiments` service.
  - **New:** `reveal_role_password()` on the workspace-level `w.postgres` service.
  - **New field:** `attachment` on `jobs.Subscription`.
  - **New field:** `replication_config` on `sharing.CreateShare` and `sharing.ShareInfo`.
  - **New enum value:** `realtime` added to five warehouse-type enums —
    `CreateWarehouseRequestWarehouseType`, `EditWarehouseRequestWarehouseType`,
    `EndpointInfoWarehouseType`, `GetWarehouseResponseWarehouseType`, and
    `WarehouseTypePairWarehouseType`.
  - **Breaking:** `effective_serverless_compute_id` removed from `jobs.RunTask`.
  - **Bug fix:** SDK and sandbox extra now accept protobuf 7.x.
- **No repo change:** `dbt-databricks 1.12.7` still pins `databricks-sdk<0.118.0`; v0.153.0
  exceeds the cap. Repo stays on **0.117.0**. Next gate: whenever dbt-databricks raises the
  cap past v0.153.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently returned HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.153.0
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-10-13 — databricks-sdk v0.152.0 new; no repo change

- **databricks-sdk v0.152.0** shipped **2026-10-13**:
  - **New fields:** `view` added to `agentkit.ManagedMemoryAddRequest`,
    `agentkit.ManagedMemoryGetRequest`, and `agentkit.ManagedMemoryReplaceRequest` —
    allows read-back of the current managed-memory view.
  - **New field:** `show_deleted` added to `apps.ListDeploymentRequest` — allows listing
    deleted app deployments.
  - **New field:** `scopes` added to `iam.CreateServicePrincipalSecretRequest` and
    `iam.ServicePrincipalSecret` (OAuth2 SP secrets) — enables scope-constrained secrets.
  - **New fields:** `slack_destination` and `teams_destination` added to
    `settings.DefaultNotificationDestinationSettings` — Slack and Teams notification
    routing for platform settings.
  - **Breaking:** `read_mask` removed from `agentkit.ManagedMemoryAddRequest`,
    `agentkit.ManagedMemoryGetRequest`, and `agentkit.ManagedMemoryReplaceRequest`.
- **No repo change:** `dbt-databricks 1.12.7` still pins `databricks-sdk<0.118.0`; v0.152.0
  exceeds the cap. Repo stays on **0.117.0**. Next gate: whenever dbt-databricks raises the
  cap past v0.152.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently returned HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.152.0
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-10-10 — databricks-sdk v0.151.0 new; no repo change

- **databricks-sdk v0.151.0** shipped **2026-10-10**:
  - **New enum values:** `model_service` added to
    `apps.AppManifestAppResourceUcSecurableSpecUcSecurableType` and
    `apps.AppResourceUcSecurableUcSecurableType` — allows Databricks Apps to reference
    model-serving endpoints as UC securable resources.
  - **Breaking changes:** none.
- **No repo change:** `dbt-databricks 1.12.6` still pins `databricks-sdk<0.118.0`; v0.151.0
  exceeds the cap. Repo stays on **0.117.0**. Next gate: whenever dbt-databricks raises the
  cap past v0.151.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently returned HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.151.0
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-10-09 — databricks-sdk v0.148.0 + v0.149.0 + v0.150.0 new

- **databricks-sdk v0.150.0** shipped **2026-10-09**:
  - **New fields:** `bedrock_mantle` and `pricing` added to `ModelProviderServiceConfig` (catalog).
  - **New enum value:** `external_model_provider_type_bedrock_mantle` added to
    `ModelProviderServiceConfigExternalModelProviderType` (catalog).
  - **Breaking changes:** none.
- **databricks-sdk v0.149.0** shipped **2026-10-08**:
  - **New package:** `databricks.sdk.service.agentkit` added; `w.agent_kit` workspace-level
    service for agent kit management.
  - **New methods:** four identity visibility filter methods added to `a.account_iam_v2`
    (create, delete, get, list).
  - **New field:** `endpoint_route` added to `ModelProviderServiceConfigModelTargetConfig`
    (catalog).
  - **New fields:** `notifications` added to `ml.MaterializedFeature`;
    `shuffle_partitions` added to `ml.StreamingMode`.
  - **New field:** `parent_path` added to `ClonePipelineRequest`, `CreatePipeline`,
    `EditPipeline`, and `PipelineSpec` (pipelines) — allows pipelines to be nested under a
    parent path in the workspace browser.
  - **New field:** `custom_template_format` added to `sql.AlertV2`.
  - **New field:** `statement_timeout` added to `CreateWarehouseRequest`,
    `EditWarehouseRequest`, `EndpointInfo`, and `GetWarehouseResponse` (sql).
  - **Breaking:** `databricks.sdk.service.mason` package removed; `w.mason` workspace-level
    service removed (was added in v0.141.0, lived for 8 releases).
- **databricks-sdk v0.148.0** shipped **2026-10-07**:
  - **New field:** `health_check` added to `apps.AppDeployment`.
  - **Breaking changes:** none.
- **No repo change:** `dbt-databricks 1.12.6` still pins `databricks-sdk<0.118.0`; all three
  releases exceed the cap. Repo stays on **0.117.0**. Next gate: whenever dbt-databricks raises
  the cap past v0.150.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently returned HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.150.0
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.149.0
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.148.0
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-10-06 — databricks-sdk v0.147.0 new

- **databricks-sdk v0.147.0** shipped **2026-10-06**:
  - **New account-level service:** `a.private_network_gateways` — account-level CRUD for
    private network gateways.
  - **New field:** `project_environment` added to `databricks.sdk.service.compute.Environment` —
    allows associating a compute environment with a specific project environment.
  - **New field:** `dataframe_schema` added to `databricks.sdk.service.ml.RequestSource` —
    allows specifying a schema for dataframe-based ML request sources.
  - **Breaking changes:** none documented in this release.
- **No repo change:** `dbt-databricks 1.12.6` still pins `databricks-sdk<0.118.0`; v0.147.0
  exceeds the cap. Repo stays on **0.117.0**. Next gate: whenever dbt-databricks raises the cap
  past v0.147.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently returned HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.147.0
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-10-02 — databricks-sdk v0.146.0 new

- **databricks-sdk v0.146.0** shipped **2026-10-02**:
  - **New field:** `environment` added to `SandboxSpec` in `databricks.sdk.service.sandbox` —
    allows specifying an environment when defining sandbox workloads.
  - **New enum value:** `table_foreign_delta_deltasharing` added to `SecurableKind` in
    `databricks.sdk.service.catalog` — new catalog securable type for foreign Delta tables
    shared via Delta Sharing.
  - **Breaking change:** `environment_variables_key` in `JobEnvironmentVariables`
    (`databricks.sdk.service.jobs`) is now required (was previously optional). Code that creates
    `JobEnvironmentVariables` objects without this field will fail after upgrading.
- **No repo change:** `dbt-databricks 1.12.6` still pins `databricks-sdk<0.118.0`; v0.146.0
  exceeds the cap. Repo stays on **0.117.0**. Next gate: whenever dbt-databricks raises the cap
  past v0.146.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently returned HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.146.0
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-10-01 — databricks-sdk v0.144.0 + v0.145.0 new

- **databricks-sdk v0.145.0** shipped **2026-10-01**:
  - **New method:** `list_commands()` added to the `w.sandbox` workspace-level service.
  - **Breaking changes:** none documented in this release.
- **databricks-sdk v0.144.0** shipped **2026-09-30**:
  - **New method:** `ai_decide()` added to the AI Functions workspace service.
  - **New field:** `environment_variables` added to `BaseRun`, `CreateJob`, and `JobSettings`
    in the Jobs service — allows environment variables to be set directly on job definitions.
  - **Breaking:** `command_path` on `DeploymentSpec` is no longer required (now optional).
  - **Breaking:** `api_secret_ref` on `SchemaRegistryConfig` is no longer required (now optional).
- **No repo change:** `dbt-databricks 1.12.5` still pins `databricks-sdk<0.118.0`; both v0.144.0
  and v0.145.0 exceed the cap. Repo stays on **0.117.0**. Next gate: whenever dbt-databricks
  raises the cap past v0.145.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently returned HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.145.0
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.144.0
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-09-26 — databricks-sdk v0.142.0 + v0.143.0 new

- **databricks-sdk v0.143.0** shipped **2026-09-26**:
  - **New fields (ML):** `job_id` and `pipeline_id` on `MaterializedFeature`
    (`databricks.sdk.service.ml`).
  - **Bug fix:** Root logger no longer configured on `databricks.sdk.runtime` import. Previously,
    import-time notebook-globals initialization used root-level logging helpers that installed
    handlers on the root logger when none existed (affecting `WorkspaceClient` and `dbutils`
    import paths as well, blocking subsequent `logging.basicConfig()` calls). Messages now route
    through the dedicated `databricks.sdk` logger instead.
  - **Breaking changes:** none.
- **databricks-sdk v0.142.0** shipped **2026-09-25**:
  - **New methods (AI Gateway):** `create_skill()`, `delete_skill()`, `finalize_skill()`,
    `get_skill()`, `list_skills()`, and `update_skill()` on `w.ai_gateway` — programmatic
    management of AI Gateway skills.
  - **Breaking changes:** none.
- **No repo change:** `dbt-databricks 1.12.5` still pins `databricks-sdk<0.118.0`; both v0.142.0
  and v0.143.0 exceed the cap. Repo stays on **0.117.0**. Next gate: whenever dbt-databricks
  raises the cap past v0.143.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently returned HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.143.0
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.142.0
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-09-23 — databricks-sdk v0.141.0 new

- **databricks-sdk v0.141.0** shipped **2026-09-23**:
  - **New package:** `databricks.sdk.service.mason` — workspace-level `w.mason` service for mason
    operations.
  - **New field:** `service_credential` on
    `ModelProviderServiceConfigGeminiEnterpriseProviderDirectConfig` (Serving).
  - **New field:** `secret_reference` on `ModelProviderServiceConfigProviderSecret` (Serving).
  - **Breaking changes:** none documented in this release.
- **No repo change:** `dbt-databricks 1.12.5` still pins `databricks-sdk<0.118.0`; v0.141.0
  exceeds the cap. Repo stays on **0.117.0**. Next gate: whenever dbt-databricks raises the cap
  past v0.141.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently returned HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.141.0
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-09-19 — databricks-sdk v0.140.0 new

- **databricks-sdk v0.140.0** shipped **2026-09-19**:
  - **New methods (AI Gateway):** `create_mcp_service_user_mapped_credential()`,
    `delete_mcp_service_user_mapped_credential()`, and `get_mcp_service_user_mapped_credential()`
    on `w.ai_gateway`.
  - **New field:** `telemetry_export_destinations` on the Apps service update config.
  - **New field:** `options` on MCP service config source connections.
  - **New field:** `header_auth` on custom provider direct config (Serving).
  - **New fields (Jobs):** `on_maintenance_complete` and `on_maintenance_start` on job/task email
    and webhook notification configs.
  - **New fields (ML):** `budget_policy_id` and `tags` on feature backfill and purge requests.
  - **New field:** `timezone_id` on `CronSchedule`.
  - **New field:** `group_name` on pipeline run-as specification.
  - **New fields (Pipelines):** `avro_options` and `protobuf_options` on transformer config.
  - **New enum values:** `tiktok_ads` connection type; `agent_service` and `skill` securable
    types; `tiktok_ads` and `smartsheet` ingestion sources; `avro` and `protobuf` transformer
    formats.
  - **Breaking changes:** none documented in this release.
- **No repo change:** `dbt-databricks 1.12.5` still pins `databricks-sdk<0.118.0`; v0.140.0
  exceeds the cap. Repo stays on **0.117.0**. Next gate: whenever dbt-databricks raises the cap
  past v0.140.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently returned HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.140.0
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-09-13 — databricks-sdk v0.139.0 new

- **databricks-sdk v0.139.0** shipped **2026-09-13**:
  - **New field:** `priority_class` on `AiRuntimeTask` (Jobs).
  - **New enum value:** `gpu_8x_b300` added to `ComputeSpecAcceleratorType` (Jobs).
  - **New field:** `uc_service_credential_name` on `AmazonBedrockConfig` (Serving).
  - **New field:** `excluded_scopes` on `CustomerFacingIngressNetworkPolicyWorkspaceApiDestination`
    (Settings).
  - **New fields:** `effective_workspace_label` and `workspace_label` on `Setting` (Settings v2).
  - **Breaking changes:** none documented in this release.
- **No repo change:** `dbt-databricks 1.12.5` still pins `databricks-sdk<0.118.0`; v0.139.0
  exceeds the cap. Repo stays on **0.117.0**. Next gate: whenever dbt-databricks raises the cap
  past v0.139.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently returned HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.139.0
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-09-11 — databricks-sdk v0.138.0 new

- **databricks-sdk v0.138.0** shipped **2026-09-11**:
  - **New field:** `unity_catalog_image_path` on `AiRuntimeTask` (Jobs).
  - **New field:** `feature_view_source` on data-source types (ML feature engineering).
  - **New fields (ML):** `budget_policy_id` and `tags` on `PublishSpec`.
  - **New field:** `development` on pipeline start-update operations.
  - **Breaking changes:** none documented in this release.
- **No repo change:** `dbt-databricks 1.12.5` still pins `databricks-sdk<0.118.0`; v0.138.0
  exceeds the cap. Repo stays on **0.117.0**. Next gate: whenever dbt-databricks raises the cap
  past v0.138.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently returned HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.138.0
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-09-09 — databricks-sdk v0.137.0 new; dlt and dbt-databricks unchanged

- **databricks-sdk v0.137.0** shipped **2026-09-09**:
  - **New method:** `purge_feature_entities()` added to `w.feature_engineering` workspace-level
    service.
  - **New field:** `deny` on `PolicyInfo`; new `policy_type_deny` enum value on `PolicyType`.
  - **New fields (ML):** `budget_policy_id` and `tags` on `IngestionConfig` and
    `MaterializedFeature`.
  - **Breaking changes:** none documented in this release.
- **No repo change:** `dbt-databricks 1.12.5` still pins `databricks-sdk<0.118.0`; v0.137.0
  exceeds the cap. Repo stays on **0.117.0**. Next gate: whenever dbt-databricks raises the cap
  past v0.137.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently returned HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.137.0
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-09-07 — databricks-sdk v0.136.0 new; dlt and dbt-databricks unchanged

- **databricks-sdk v0.136.0** shipped **2026-09-07**:
  - **New package:** `databricks.sdk.service.domains` — workspace-level `w.domains` service for
    domain management.
  - **New fields (ML feature engineering):** `entity_columns` and `timeseries_column` on
    `DeltaTableSource`; `filter_condition` and `inputs` on `Feature`; `extra_parameters` and
    `function_type` on `Function`; `entity_column_identifiers` and `timeseries_column_identifier`
    on `KafkaSource`; `cron_schedule` on `MaterializedFeature`; `continuous` on `TimeWindow`.
  - **Breaking changes:** none documented in this release.
- **No repo change:** `dbt-databricks 1.12.5` still pins `databricks-sdk<0.118.0`; v0.136.0
  exceeds the cap. Repo stays on **0.117.0**. Next gate: whenever dbt-databricks raises the cap
  past v0.136.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently returned HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.136.0
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-09-04 — databricks-sdk v0.135.0 new; prior "v1.0.0" entry corrected to v0.134.0

- **Prior entry correction:** The 2026-09-03 entry described a "v1.0.0" release, but the tag
  `v1.0.0` does not exist on `databricks/databricks-sdk-py` (returns HTTP 404). The content of
  that entry matches **v0.134.0** (released 2026-09-03) exactly. Future entries use the correct
  version label.
- **databricks-sdk v0.135.0** shipped **2026-09-04**:
  - **New:** `execute_command_sync()` method for the `w.sandbox` workspace-level service.
  - **New fields (ML):** `mode` on `CronSchedule`; `time_window` on `Feature`; `full_feature_name`
    on `PublishSpec`.
  - **Breaking:** `first_token_timeout` removed from `ModelServiceConfigRoutingConfig`;
    `request_tag_key` and `request_tag_value` removed from `RateLimit`; `rate_limit_key_request_tag`
    enum value removed from `RateLimitRateLimitKey`.
- **No repo change:** `dbt-databricks 1.12.5` still pins `databricks-sdk<0.118.0`; both v0.134.0
  and v0.135.0 exceed the cap. Repo stays on **0.117.0**. Next gate: whenever dbt-databricks
  raises the cap past v0.135.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently returned HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.135.0
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.134.0
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-09-03 — databricks-sdk v1.0.0 first major release (adapter cap still binds)

- **Databricks SDK for Python v1.0.0** shipped **2026-09-03** — the first stable major version.
- **Breaking changes:**
  - Pipelines: `TableSpec.source_table` and `SchemaSpec.source_schema` are now optional (previously
    required); absence is valid for streaming/message-bus connectors that do not use these fields.
  - `disabled` field removed from `InferenceTableConfig`.
  - `owner` removed from `McpService`, `ModelProviderService`, and `ModelService`.
  - Multiple ML feature-engineering fields removed (`Feature`, `Function`, `KafkaSource`,
    `MaterializedFeature`).
  - `traffic_splitting` removed from model-service routing configuration.
- **New services:** `aifunctions` and `sandbox` workspace-level packages; Workspace AI Functions
  service; Workspace Sandbox service.
- **New methods:** `update_deployment()` (Bundle Deployments); `genie_cancel_response()` (Genie);
  external group/user/service-principal retrieval (Account IAM); feature backfill, operation
  cancellation, and monitoring (Feature Engineering); Postgres snapshot management and scheduling.
- **Notable field additions:** GPU acceleration types (H100, B300), RabbitMQ connector options,
  provisioned-capacity management across Catalog/ML/Jobs.
- **No repo change:** `dbt-databricks 1.12.5` still pins `databricks-sdk<0.118.0`, so the resolved
  environment stays on **0.117.0**. v1.0.0 far exceeds the cap; the next gate is whenever
  dbt-databricks raises the cap past v1.0.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently returned HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v1.0.0
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-08-26 — databricks-sdk 0.128.0–0.133.0 (six releases; adapter cap still binds)

Six new SDK releases since the 2026-08-12 entry. All remain out of reach under the
`dbt-databricks 1.12.4` cap of `databricks-sdk<0.118.0`; the repo stays on **0.117.0**.

- **v0.128.0** (2026-08-13): New IAM v2 management methods for account- and workspace-level
  groups, users, and service principals (`create_group`, `create_user`,
  `create_service_principal`, plus delete/get/list/update variants and proxy counterparts).
  `create_time` and `update_time` fields added to `GenieSpace`. Breaking: `new_cluster` field
  on `JobCluster` is no longer required.
- **v0.129.0** (2026-08-15): `agent_type` on `GenieConversationSummary`; `group_id` on
  `DirectGroupMember`; `effective_serverless_compute_id` on `RunTask`; `pipeline_channel` on
  `NewPipelineSpec`; `text_attachment_purpose_answer` enum value for `TextAttachmentPurpose`.
  Breaking: four `list_*` methods on Account/WorkspaceIamV2 now return paginated results
  (`list_direct_group_members`, `list_workspace_assignment_details`, and proxy variants).
- **v0.130.0** (2026-08-16): `linkedin_ads_options` and `marketo_options` added to
  `ConnectorOptions`; `pg_specific_type_halfvec` and `pg_specific_type_varchar` enum values for
  PostgreSQL synced tables. Breaking: `list_workspace_assignments` and
  `list_workspace_assignments_proxy` on Account/WorkspaceIamV2 now paginated.
- **v0.131.0** (2026-08-17): `action_type` and `status` on `bundledeployments.Operation` changed
  to optional. Breaking: `create_operation()` removed from `w.bundle_deployments`.
- **v0.132.0** (2026-08-18): Apps gain `default_git_source`, `git_source`, and `source_code_path`
  on `App`; `GitRepository` gains `auto_deploy` and `caller_credential_id`. ML `Function` gains
  `custom_udf`. Pipelines `GetPipelineResponse` gains `effective_serverless_compute_id`. No
  breaking changes.
- **v0.133.0** (2026-08-19): `enabled_telemetry_features` added to
  `serving.TelemetryConfig`. No breaking changes.
- **No repo change:** all six releases exceed the `<0.118.0` adapter cap; the next gate is
  whenever `dbt-databricks` raises the cap past 0.133.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently returned
  HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.128.0
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.129.0
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.130.0
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.131.0
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.132.0
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.133.0
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-08-12 — databricks-sdk 0.127.0 released (adapter cap still binds)

- **Databricks SDK for Python 0.127.0** shipped **2026-08-12**. Additions: Jobs service gains
  `mlflow_artifact_location` on `AiRuntimeTask`, `trigger_details` on `BaseJob`/`Job`, and
  `triggers` on `CreateJob`/`JobSettings`; Pipelines service gains `api_source_connector_options`
  on `ConnectorOptions` and `api_source_connector_config` on `SourceConfig`; Settings service
  gains `all_vpc_sc_services` and `google_api_endpoints` on `GcpEndpoint`. No breaking changes
  documented.
- **No repo change:** `dbt-databricks 1.12.4` still pins `databricks-sdk<0.118.0`, so the
  resolved environment stays on **0.117.0**. Versions 0.118.0–0.127.0 all exceed the cap;
  the next gate is whenever dbt-databricks raises the cap past 0.127.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently returned
  HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.127.0
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-08-11 — databricks-sdk 0.126.0 released (adapter cap still binds)

- **Databricks SDK for Python 0.126.0** shipped **2026-08-11**. Key changes:
  - **Apps:** `forward_user_access_token` field added to `App` and `AppUpdate`.
  - **Catalog:** `include_value` field added to `GetSecretRequest`.
  - **Jobs:** `docker_image_url` field added to `AiRuntimeTask`.
  - **Serving:** `gpu_xlarge_8` added as a new enum value for `ServedModelInputWorkloadType`
    and `ServingModelWorkloadType`.
  - **Settings:** `legacy_mode` added to
    `CustomerFacingIngressNetworkPolicyCrossWorkspaceAccessRestrictionMode`.
  - **Breaking — IAMv2:** `account_sp_status` and `display_name` are now required fields on
    `ServicePrincipal`; `account_user_status`, `full_name`, and `username` are now required on
    `User`.
  - **Breaking — Catalog browsing:** `include_browse` removed from `GetMcpServiceRequest`,
    `GetModelProviderServiceRequest`, `GetModelServiceRequest`, `ListMcpServicesRequest`,
    `ListModelProviderServicesRequest`, and `ListModelServicesRequest`; `browse_only` removed
    from `McpService`, `ModelProviderService`, and `ModelService`.
- **No repo change:** `dbt-databricks 1.12.3` still pins `databricks-sdk<0.118.0`, so the
  resolved environment stays on **0.117.0**. Versions 0.118.0–0.126.0 all exceed the
  cap; the next gate is whenever dbt-databricks raises the cap past 0.126.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently returned
  HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.126.0
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-08-06 — databricks-sdk 0.124.0 and 0.125.0 released (adapter cap still binds)

- **Databricks SDK for Python 0.124.0** shipped **2026-08-04**. Key additions: explicit
  `group_id`, `service_principal_id`, and `user_id` identifier fields added to IAM entity
  types (Group, ServicePrincipal, User); `kinesis_stream_config` for ML streaming source
  configurations; `mode` field for pipeline update operations. Breaking changes: `state` field
  type changed from enum to string in `bundledeployments.Operation` and
  `bundledeployments.Resource`; AWS access credentials removed from Amazon Bedrock model
  provider config; Azure authentication credentials removed from Azure OpenAI and Microsoft
  Foundry providers; `internal_id` removed from all three IAM types (superseded by the new
  explicit ID fields).
- **Databricks SDK for Python 0.125.0** shipped **2026-08-05**. Additions: billing alert/budget
  configs gain `principal_overrides`, `scope_type`, and `resource_type` fields plus a new
  `block_usage` enum value for `ActionConfigurationType`; `PolicyInfo` gains a `grant` field;
  `netsuite` added as a `ConnectionType`; `policy_type_grant` added to `PolicyType`; `Transformer`
  class gains `input_column` and `output_column` fields in the Pipelines service. No breaking
  changes documented.
- **No repo change:** `dbt-databricks 1.12.3` still pins `databricks-sdk<0.118.0`, so the
  resolved environment stays on **0.117.0**. Versions 0.118.0–0.125.0 all remain above the cap;
  the next gate is whenever dbt-databricks raises the cap past 0.125.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently returned HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.124.0
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.125.0
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-07-31 — databricks-sdk 0.123.0 released (adapter cap still binds)

- **Databricks SDK for Python 0.123.0** shipped **2026-07-30**. Highlights: new
  `w.ai_gateway` workspace-level service for AI Gateway; `update_operation()` for
  bundle deployments; `patch_telemetry_config()` for serving endpoints. New fields across
  bundle deployments (`last_successful_version_id`, `updated_by`, `sequence_id`,
  `previous_version_id`), compute clusters (`dependency_mode`), and SQL alerts
  (`parameters`). Breaking changes: `create_deployment()` argument order changed;
  `deployment_id` removed from `CreateDeploymentRequest`; `lifetime` field removed from
  `TimeWindow`.
- **No repo change:** `dbt-databricks 1.12.3` still pins `databricks-sdk<0.118.0`, so the
  resolved environment stays on **0.117.0**. Versions 0.118.0–0.123.0 all remain above the
  cap; the next gate is whenever dbt-databricks raises the cap past 0.123.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently returned
  HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.123.0
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-07-22 — databricks-sdk 0.122.0 released (adapter cap still binds)

- **Databricks SDK for Python 0.122.0** shipped **2026-07-21**. Highlights: clean rooms service gains
  `list_clean_room_task_runs_handler()`; Postgres service adds six new CDF config methods
  (create/delete/get + status queries); pipeline connectors add Reddit, Google Ads, and TikTok
  sources; Jobs service gains `performance_target` field; compute instance pools get Azure capacity
  reservation options; workspace repos support Git CLI mode; serving telemetry tracks table names and
  profile IDs. Breaking changes: `internal_id` changed from int to string on Group, ServicePrincipal,
  and User objects; `AiRuntimeTask.code_source_path` field removed; `TimeWindow.long_rolling` option
  removed; various IAM v2 method paths modified.
- **No repo change:** `dbt-databricks 1.12.2` pins `databricks-sdk<0.118.0`, so the resolved
  environment stays on **0.117.0**. Versions 0.118.0–0.122.0 all remain above the cap; the next
  gate is whenever dbt-databricks raises the cap past 0.122.0.
- **SDP / platform release notes:** returned HTTP 403 again — no new Lakeflow/SDP entries confirmed.

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.122.0
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-07-18 — databricks-sdk 0.121.0 released (adapter cap still binds)

- **Databricks SDK for Python 0.121.0** shipped **2026-07-17**. Highlights: workspace-level grants
  methods added; API enhancements across jobs, ML, and serving services. Breaking changes:
  `include_browse` removed from secret operations; several fields removed from ML aggregation
  functions.
- **No repo change:** `dbt-databricks 1.12.2` pins `databricks-sdk<0.118.0`, so the resolved
  environment stays on **0.117.0**. Versions 0.118.0–0.121.0 all remain above the cap; the next
  gate is whenever dbt-databricks raises the cap past 0.121.0.
- **SDP / platform release notes:** not checked this run (prior runs consistently returned HTTP 403).

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.121.0
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-07-10 — SDK cap unlocked: 0.117.0 now reachable via dbt-databricks 1.12.2

- **No new databricks-sdk release** since 0.120.0 (2026-07-02). Latest remains 0.120.0.
- **Cap lifted by dbt-databricks 1.12.2** (2026-07-09): adapter upper bound raised to
  `<0.118.0` (was `<0.105.0`). After upgrading and re-locking, the repo environment moves
  from **0.104.0 → 0.117.0** — the highest version satisfying the new cap.
- **Still out of reach:** 0.118.0, 0.119.0, and 0.120.0 are all above `<0.118.0`. The next gate
  is whenever dbt-databricks raises the cap past 0.120.0.
- **SDP / platform release notes:** HTTP 403 again this run — no new Lakeflow/SDP entries confirmed.

Sources:
- https://github.com/databricks/dbt-databricks/releases/tag/v1.12.2
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-07-03 — databricks-sdk 0.120.0 released (adapter cap still binds)

- **Databricks SDK for Python 0.120.0** shipped **2026-07-02**. Highlights: `download_message_attachment_visualization()` added to the Genie workspace service; new `sql_condition` fields across job trigger-related classes; `full_name` field added to IAM User (paired with breaking change below); `excluded_schemas` for `CatalogConfig`; `telemetry_config` across serving endpoint classes; `status_message` for `AiRuntimeTaskOutput`; PostgreSQL service additions (`replace_existing`, pooled host options, autoscaling limits). Breaking change — **`name` field removed from `databricks.sdk.service.iamv2.User`** (replaced by `full_name`); code calling `.name` on an IAM User object will break on 0.120.0+.
- **No repo change:** `dbt-databricks 1.12.1` still pins `databricks-sdk<0.105.0`, so the resolved environment stays on **0.104.0**. The `iamv2.User.name` breaking change is therefore irrelevant to this repo until the adapter cap is lifted.
- **SDP / platform release notes** returned HTTP 403 this run — no new Lakeflow/SDP entries confirmed.

Sources:
- https://github.com/databricks/databricks-sdk-py/releases/tag/v0.120.0

---

## 2026-06-25 — databricks-sdk 0.119.0 released (adapter cap still binds)

- **Databricks SDK for Python 0.119.0** shipped **2026-06-24**. Highlights: meta-harness user-agent
  detection via `OMNIGENT` env var; new `cancel_pending_cluster_enforcement()` for workspace policy
  compliance; `ai_runtime_task` and `ai_runtime_task_output` fields in the jobs service; `xlarge`
  compute sizing option; breaking change — `replicate_workspace_assets` is now optional (was
  required) in workspace-set disaster recovery configurations.
- **No repo change:** `dbt-databricks 1.12.1` still pins `databricks-sdk<0.105.0`, so the resolved
  environment stays on **0.104.0**. Watch dbt-databricks releases for the cap bump.
- **SDP / platform release notes** returned HTTP 403 this run — no new Lakeflow/SDP entries confirmed.

Sources:
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-06-18 — databricks-sdk 0.118.0 released (adapter cap still binds)

- **Databricks SDK for Python 0.118.0** shipped **2026-06-18** (today). Highlights: data API methods
  for the PostgreSQL service, an Azure capacity-reservation-group attribute, and serverless compute
  support for pipelines. (0.117.0 on 2026-06-11 added OIDC token caching and made
  `WorkspaceClient.dbutils` lazy.)
- **No repo change:** `dbt-databricks 1.12.1` still pins `databricks-sdk<0.105.0`, so the resolved
  environment stays on **0.104.0**. 0.117.x/0.118.0 are out of reach until the adapter relaxes the
  cap — keep watching dbt-databricks releases for that bump rather than the SDK side.
- **No new SDP / platform release notes** to fold in since the 2026-06-17 entry.

Sources:
- https://github.com/databricks/databricks-sdk-py/releases

---

## 2026-06-17 — serverless bundle task behavior from live deployment

- **Serverless-only workspace:** bundle deployment failed until job clusters/libraries were replaced
  with serverless task `environment_key` plus a shared `environments` specification.
- **Run-output workflow:** multi-task parent run output is not supported; use
  `databricks jobs get-run <parent-run-id> --output json` to find each `tasks[].run_id`, then call
  `databricks jobs get-run-output <task-run-id> --output json`.
- **Successful run:** the dev bundle reached `TERMINATED SUCCESS` after landing `workspace.raw`
  demo tables via Spark and running the Databricks dbt task against warehouse `b8e5ba2ff75d1ce5`.
- **Upstream opportunity:** Databricks docs/examples could better connect Asset Bundle serverless
  `environment_key`, dbt tasks, Python task logs, and the parent-vs-task run-output CLI pattern.

Sources:
- https://docs.databricks.com/api/workspace/jobs/create
- https://docs.databricks.com/api/workspace/jobs/getrunoutput
- https://docs.databricks.com/aws/en/compute/serverless/dependencies

---

## 2026-06-17 — bundle host rule + SDK refresh

- **Asset Bundle host configuration**: current Databricks CLI validation rejects variable
  interpolation in `workspace.host` because that field configures authentication. Use
  `DATABRICKS_HOST`, an explicit CLI profile, or a literal host in target-specific local config
  instead of `${var.workspace_host}`.
- **Databricks SDK for Python**: latest release is **0.117.0** (2026-06-11), but
  `dbt-databricks 1.12.1` currently requires `databricks-sdk>=0.68.0,<0.105.0`. The repo therefore
  stays on **0.104.0** until the adapter relaxes that cap.
- **Platform watch**: June 2026 platform notes include Lakeflow Designer GA, AUTO CDC flows for
  streaming tables in Databricks SQL GA, OIDC support for sharing to Iceberg clients, and more
  Lakeflow/Unity Catalog improvements worth watching for future examples.

Sources:
- https://docs.databricks.com/aws/en/dev-tools/bundles/variables
- https://github.com/databricks/databricks-sdk-py/releases
- https://docs.databricks.com/aws/en/release-notes/product/

---

## 2026-06-16 — seed: DLT → Lakeflow SDP rename + 2026 features

- **Delta Live Tables (DLT) renamed to Lakeflow Spark Declarative Pipelines (SDP).** No migration
  required — existing DLT code runs unchanged under SDP. (Note: unrelated to dlthub's `dlt` library.)
- **Lakeflow** is the umbrella: **Connect** (ingestion), **Spark Declarative Pipelines** (ex-DLT),
  **Jobs** (ex-Workflows).

SDP features/improvements shipped **Jan 14 – Feb 25, 2026**:
- **Type widening** for Delta tables — broaden column types without a full pipeline reset (schema
  evolution that previously needed manual intervention).
- **Data-quality expectations stored in Unity Catalog** — version-controlled, auditable, shareable
  across pipelines.
- **Queued execution mode** — concurrent update requests queue and run sequentially instead of
  failing with conflicts.
- **New flow syntax** for creating streaming tables — more direct, declarative streaming definitions.

Sources:
- https://docs.databricks.com/aws/en/release-notes/dlt/2026
- https://docs.databricks.com/aws/en/ldp/where-is-dlt

> Refresh: fetch the SDP 2026 release-notes page + platform release notes (see ../sources.md).
