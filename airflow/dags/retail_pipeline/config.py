"""Folder paths and Cosmos (dbt) settings."""
from pathlib import Path

from cosmos import ExecutionConfig, ProfileConfig, ProjectConfig

# folders inside the Docker container (see the volumes in docker-compose.yml)
PROJECT_DIR = Path("/opt/airflow/project")
LANDING_DIR = PROJECT_DIR / "data" / "landing"
DBT_PROJECT_DIR = Path("/opt/airflow/dbt/dbt_retail")

# dbt is installed in its own virtual environment (see the Dockerfile)
DBT_EXECUTABLE = "/opt/airflow/dbt_venv/bin/dbt"

# Airflow connection to Snowflake (created from the .env values in docker-compose.yml)
SNOWFLAKE_CONN_ID = "snowflake_retail"

# Cosmos: where the dbt project is, how to connect, and where dbt is installed
project_config = ProjectConfig(dbt_project_path=DBT_PROJECT_DIR)

profile_config = ProfileConfig(
    profile_name="retail",
    target_name="dev",
    profiles_yml_filepath=DBT_PROJECT_DIR / "profiles.yml",
)

execution_config = ExecutionConfig(dbt_executable_path=DBT_EXECUTABLE)