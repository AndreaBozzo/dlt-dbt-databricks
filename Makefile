# Shortcuts around uv + dlt + dbt. Run `make help` to list targets.
# On Windows, run these from Git Bash (the Makefile uses POSIX sh).
# .env is loaded automatically via `dotenv` for dlt scripts; for dbt targets we export vars here.

DBT_DIR := transformation/dbt_databricks
# dbt looks for profiles.yml in --profiles-dir; we keep it next to the project.
DBT := uv run dbt
DBT_DIR_ARGS := --project-dir $(DBT_DIR) --profiles-dir $(DBT_DIR)

.DEFAULT_GOAL := help

.PHONY: help setup doctor doctor-online lint fmt \
        agent-gate radar-check \
        dlt-rest dlt-sql dlt-merge dlt-cdc dlt-iceberg dlt-contracts dlt-zerobus \
        dbt-deps dbt-parse dbt-debug dbt-build dbt-test e2e e2e-duckdb

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
	  | awk 'BEGIN{FS=":.*?## "}{printf "  \033[36m%-14s\033[0m %s\n", $$1, $$2}'

setup: ## Install the locked Python and dbt dependencies
	uv sync --locked
	$(DBT) deps $(DBT_DIR_ARGS)

doctor: ## Check local readiness for dlt, dbt, Databricks CLI, and bundle config
	uv run python orchestration/doctor.py

doctor-online: ## Run doctor plus authenticated Databricks bundle validation
	uv run python orchestration/doctor.py --online

agent-gate: ## Build an agent-ready claims quality gate packet (offline sample by default)
	uv run python orchestration/agentic_quality_gate.py --sample

radar-check: ## Check updates/adoption.toml against uv.lock and the dbt config (offline, read-only)
	uv run --frozen python orchestration/check_radar.py

lint: ## Ruff lint
	uv run ruff check .

fmt: ## Ruff format
	uv run ruff format .

# --- dlt ingestion ---
dlt-rest: ## Run the REST API -> Databricks example
	uv run python ingestion/pipelines/rest_api_to_databricks.py
dlt-sql: ## Run the SQL database -> Databricks example
	uv run python ingestion/pipelines/sql_database_to_databricks.py
dlt-merge: ## Run the merge/incremental advanced example
	uv run python ingestion/advanced/merge_incremental.py

dlt-cdc: ## Mirror two complete snapshots, including deletions (Databricks or DuckDB)
	uv run python ingestion/advanced/cdc_merge.py
dlt-iceberg: ## Run the Iceberg table_format advanced example
	uv run python ingestion/advanced/iceberg_table_format.py
dlt-contracts: ## Run the schema-contracts advanced example
	uv run python ingestion/advanced/data_contracts.py
dlt-zerobus: ## Append events with Databricks Zerobus (workspace + service principal required)
	uv run python ingestion/advanced/zerobus_append.py

# --- dbt transformation ---
dbt-deps: ## Install dbt packages
	$(DBT) deps $(DBT_DIR_ARGS)
dbt-parse: ## Parse the dbt project (no warehouse writes)
	$(DBT) parse $(DBT_DIR_ARGS)
dbt-debug: ## Check dbt warehouse connectivity
	$(DBT) debug $(DBT_DIR_ARGS)
dbt-build: ## Run + test all dbt models
	$(DBT) build $(DBT_DIR_ARGS)
dbt-test: ## Run dbt tests only
	$(DBT) test $(DBT_DIR_ARGS)

# --- end to end ---
e2e: ## Run dlt ingestion then dbt build in one process (Databricks)
	uv run python orchestration/run_e2e.py

e2e-duckdb: ## Warehouse-free lane: dlt -> DuckDB -> dbt -> quality gate (what CI runs)
	uv run python orchestration/run_e2e.py --lane duckdb
