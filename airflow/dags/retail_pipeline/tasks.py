import csv
import logging
import subprocess

from airflow.providers.snowflake.hooks.snowflake import SnowflakeHook
from airflow.sdk import task

from retail_pipeline.config import (
    DBT_EXECUTABLE,
    DBT_PROJECT_DIR,
    LANDING_DIR,
    PROJECT_DIR,
    SNOWFLAKE_CONN_ID,
)

log = logging.getLogger(__name__)


def run_command(command: list) -> None:
    log.info("Running: %s", " ".join(command))
    result = subprocess.run(command, cwd=PROJECT_DIR, capture_output=True, text=True)
    log.info(result.stdout)
    if result.returncode != 0:
        log.error(result.stderr)
        raise RuntimeError(f"Command failed with exit code {result.returncode}")




@task(task_id="generate_data")
def generate_data(ds=None):
    run_command(["python", "generator/daily_data.py", "--date", ds])


@task.sensor(task_id="wait_for_source_files", poke_interval=10, timeout=120)
def wait_for_source_files(ds=None) -> bool:
    folder = LANDING_DIR / ds
    files = ["sales.csv", "returns.csv", "products.csv", "customers.csv"]
    return all((folder / name).exists() for name in files)


@task.branch(task_id="check_new_data")
def check_new_data(ds=None) -> str:
    with open(LANDING_DIR / ds / "sales.csv", newline="", encoding="utf-8") as f:
        rows = sum(1 for _ in csv.reader(f)) - 1          # minus the header line
    log.info("sales.csv has %d rows", rows)
    return "load_to_bronze" if rows > 0 else "skip_load"   # the id of the next task


@task(task_id="load_to_bronze")
def load_to_bronze(ds=None):
    run_command(["python", "loader/load_to_bronze.py", "--date", ds])


@task(task_id="verify_bronze_load")
def verify_bronze_load(ds=None):
    hook = SnowflakeHook(snowflake_conn_id=SNOWFLAKE_CONN_ID)
    count = hook.get_first(
        "select count(*) from RETAIL_DB.BRONZE.RAW_SALES where _source_file like %(pattern)s",
        parameters={"pattern": f"%sales/{ds}/%"},
    )[0]
    log.info("Bronze has %d sales rows for %s", count, ds)
    if count == 0:
        raise ValueError(f"No sales rows in Bronze for {ds}")


@task(task_id="dbt_source_freshness")
def dbt_source_freshness():
    run_command([
        DBT_EXECUTABLE, "source", "freshness",
        "--project-dir", str(DBT_PROJECT_DIR),
        "--profiles-dir", str(DBT_PROJECT_DIR),
    ])