"""REST API → Databricks (Unity Catalog, Delta).

Demonstrates dlt's declarative `rest_api` source: a parent→child
relationship (`posts` → `comments`), and merge loading — landed as Delta tables in the `raw`
schema that the dbt project reads from.

Source: https://jsonplaceholder.typicode.com (public, no auth) so the example runs out of the box.

Run:  uv run python ingestion/pipelines/rest_api_to_databricks.py
"""

from __future__ import annotations

import argparse
import inspect
import json
import os
import sys
import time
import uuid
from pathlib import Path
from urllib.request import urlopen

_THIS_FILE = Path(globals().get("__file__", inspect.currentframe().f_code.co_filename)).resolve()
sys.path.insert(0, str(_THIS_FILE.parents[1]))

from _ingestion_audit import (  # noqa: E402
    AUDIT_TABLE,
    REST_SOURCE,
    audit_table_ddl,
    record_dlt_load,
)

JSONPLACEHOLDER_URL = "https://jsonplaceholder.typicode.com/"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Load the REST API demo source into Databricks.")
    parser.add_argument(
        "--catalog",
        help="Unity Catalog catalog for dlt destination credentials.",
    )
    parser.add_argument(
        "--dataset-name",
        help="Raw schema (defaults to DLT_DATASET_NAME or raw).",
    )
    parser.add_argument("--base-url", default=JSONPLACEHOLDER_URL, help="REST API base URL.")
    parser.add_argument(
        "--load-mode",
        choices=("dlt", "spark"),
        default="dlt",
        help=(
            "Use dlt's Databricks destination, or Spark table writes for Databricks "
            "serverless demos."
        ),
    )
    return parser.parse_args()


def build_source(base_url: str = JSONPLACEHOLDER_URL):
    """A declarative REST API source: two endpoints with a parent/child dependency."""
    from dlt.sources.rest_api import rest_api_source

    return rest_api_source(
        {
            "client": {
                "base_url": base_url,
                "paginator": "single_page",  # this demo API is not paginated
            },
            "resource_defaults": {
                "write_disposition": "merge",  # upsert on primary_key across runs
                "primary_key": "id",
            },
            "resources": [
                # Top-level resource → table raw.rest_posts
                {
                    "name": "rest_posts",
                    "endpoint": {"path": "posts"},
                },
                # Child resource: one request per post id, → table raw.rest_comments
                {
                    "name": "rest_comments",
                    "endpoint": {
                        "path": "posts/{post_id}/comments",
                        "params": {
                            "post_id": {
                                "type": "resolve",
                                "resource": "rest_posts",
                                "field": "id",
                            }
                        },
                    },
                },
            ],
        }
    )


def fetch_json(path: str, base_url: str = JSONPLACEHOLDER_URL) -> list[dict[str, object]]:
    with urlopen(f"{base_url.rstrip('/')}/{path}", timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))


def shape_posts(rows: list[dict[str, object]], load_id: str) -> list[dict[str, object]]:
    """Map raw API posts to the dlt "raw contract" that dbt's stg_rest_posts reads.

    The Spark landing fallback must emit the same snake_case columns plus dlt's bookkeeping
    columns (_dlt_load_id AND _dlt_id) that the dlt destination would. Omitting _dlt_id once
    broke the other lane: dlt's later MERGE into the Spark-created table failed on the
    missing column.
    """
    return [
        {
            "id": row["id"],
            "user_id": row["userId"],
            "title": row["title"],
            "body": row["body"],
            "_dlt_load_id": load_id,
            "_dlt_id": uuid.uuid4().hex[:14],
        }
        for row in rows
    ]


def shape_comments(rows: list[dict[str, object]], load_id: str) -> list[dict[str, object]]:
    """Map raw API comments to the dlt "raw contract" that dbt's stg_rest_comments reads."""
    return [
        {
            "id": row["id"],
            "post_id": row["postId"],
            "name": row["name"],
            "email": row["email"],
            "body": row["body"],
            "_dlt_load_id": load_id,
            "_dlt_id": uuid.uuid4().hex[:14],
        }
        for row in rows
    ]


def run_with_spark(catalog: str, dataset_name: str, base_url: str = JSONPLACEHOLDER_URL) -> None:
    from pyspark.sql import SparkSession

    spark = SparkSession.builder.getOrCreate()
    load_id = str(time.time())
    posts = shape_posts(fetch_json("posts", base_url), load_id)
    comments = shape_comments(fetch_json("comments", base_url), load_id)

    raw = f"`{catalog}`.`{dataset_name}`"
    spark.sql(f"CREATE SCHEMA IF NOT EXISTS {raw}")
    # Explicit schemas also let a verified empty API response commit a table.
    tables = (
        ("rest_posts", posts, "id LONG, user_id LONG, title STRING, body STRING"),
        (
            "rest_comments",
            comments,
            "id LONG, post_id LONG, name STRING, email STRING, body STRING",
        ),
    )
    for table_name, rows, columns in tables:
        (
            spark.createDataFrame(rows, f"{columns}, _dlt_load_id STRING, _dlt_id STRING")
            .write.format("delta")
            .mode("overwrite")
            .option("overwriteSchema", "true")
            .saveAsTable(f"{raw}.`{table_name}`")
        )
        print(f"Wrote {len(rows)} rows to {catalog}.{dataset_name}.{table_name}")

    # The Delta writes are separate transactions. Publish freshness only after both succeed.
    audit = f"{raw}.{AUDIT_TABLE}"
    spark.sql(audit_table_ddl(audit, "TIMESTAMP"))
    spark.sql(
        f"INSERT INTO {audit} (source_name, load_id, committed_at) "
        f"VALUES ('{REST_SOURCE}', '{load_id}', current_timestamp())"
    )


def run_with_dlt(
    catalog: str | None, dataset_name: str | None, base_url: str = JSONPLACEHOLDER_URL
) -> None:
    from _common import DATASET_NAME, demo_pipeline

    if catalog:
        os.environ["DESTINATION__DATABRICKS__CREDENTIALS__CATALOG"] = catalog
    pipeline = demo_pipeline("rest_api_demo", dataset_name=dataset_name or DATASET_NAME)
    load_info = pipeline.run(build_source(base_url))
    record_dlt_load(load_info, REST_SOURCE, {"rest_posts", "rest_comments"})
    print(load_info)


def main() -> None:
    args = parse_args()
    if args.load_mode == "spark":
        if not args.catalog:
            raise ValueError("--catalog is required when --load-mode spark")
        run_with_spark(
            args.catalog, args.dataset_name or os.getenv("DLT_DATASET_NAME", "raw"), args.base_url
        )
    else:
        run_with_dlt(args.catalog, args.dataset_name, args.base_url)


if __name__ == "__main__":
    main()
