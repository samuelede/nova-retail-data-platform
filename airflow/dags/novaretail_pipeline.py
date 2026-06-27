from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.bash import BashOperator

# Optional orchestration alternative to Windows Task Scheduler.
# Runs the same pipeline module on a daily schedule.

default_args = {
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="novaretail_pipeline",
    start_date=datetime(2026, 6, 5),
    schedule_interval="@daily",
    catchup=False,
    default_args=default_args,
    tags=["nova-retail", "etl"],
) as dag:

    # Runs the pipeline as a module from the project root.
    # NOTE: requires the project code + Spark + deps to be available
    # to the Airflow worker (e.g. mount the repo and pip install).
    run_pipeline = BashOperator(
        task_id="run_pipeline",
        bash_command="cd /opt/project && python -m python.pipeline",
    )

    run_pipeline
