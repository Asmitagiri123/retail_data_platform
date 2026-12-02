"""dbt DAG: Astronomer Cosmos turns every dbt model, seed, snapshot and test into an Airflow task."""
from datetime import datetime, timedelta

from cosmos import DbtDag, RenderConfig
from cosmos.constants import TestBehavior

from retail_pipeline.config import execution_config, profile_config, project_config

retail_dbt_transform = DbtDag(
    dag_id="retail_dbt_transform",
    project_config=project_config,
    profile_config=profile_config,
    execution_config=execution_config,
    render_config=RenderConfig(test_behavior=TestBehavior.AFTER_EACH),
    operator_args={"install_deps": False},        
    start_date=datetime(2026, 11, 24),
    schedule=None,                                
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=1)},
    max_active_tasks=2,                           
    is_paused_upon_creation=False,                
    tags=["retail", "dbt", "cosmos"],
)