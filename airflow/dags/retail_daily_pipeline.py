from datetime import datetime, timedelta

from airflow.providers.standard.operators.empty import EmptyOperator
from airflow.providers.standard.operators.trigger_dagrun import TriggerDagRunOperator
from airflow.sdk import dag

from retail_pipeline.callbacks import notify_failure
from retail_pipeline.tasks import (
    check_new_data,
    dbt_source_freshness,
    generate_data,
    load_to_bronze,
    verify_bronze_load,
    wait_for_source_files,
)


@dag(
    dag_id="retail_daily_pipeline",
    start_date=datetime(2026, 11, 24),
    schedule="@daily",
    catchup=False,
    max_active_runs=1,
    default_args={
        "retries": 2,                              
        "retry_delay": timedelta(minutes=2),      
        "on_failure_callback": notify_failure,    
    },
    tags=["retail", "ingestion"],
)
def retail_daily_pipeline():
    generate = generate_data()
    wait = wait_for_source_files()
    check = check_new_data()
    load = load_to_bronze()
    skip = EmptyOperator(task_id="skip_load")
    verify = verify_bronze_load()
    freshness = dbt_source_freshness()
    run_dbt = TriggerDagRunOperator(
        task_id="trigger_dbt_transform",
        trigger_dag_id="retail_dbt_transform",
        wait_for_completion=True,                  
        reset_dag_run=True,                       
    )

    generate >> wait >> check >> [load, skip]
    load >> verify >> freshness >> run_dbt


retail_daily_pipeline()