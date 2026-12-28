import os
from datetime import datetime
from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator

default_args = {"owner": "vizarr", "start_date": datetime(2026, 1, 1), "retries": 1}

with DAG(dag_id="olist_medallion_pipeline", default_args=default_args,
         schedule="@daily", catchup=False) as dag:
    bronze_ingestion = BashOperator(
        task_id="bronze_ingestion",
        bash_command="cd /opt/airflow && PYTHONPATH=/opt/airflow DB_HOST=postgres DB_PORT=5432 DB_USER=airflow DB_NAME=olist_dw DB_PASSWORD=$POSTGRES_PASSWORD RAW_PATH=/opt/airflow/data/raw/ python scripts/ingestion/ingest_bronze.py",
    )
    dbt_transform = BashOperator(
        task_id="dbt_transform",
        bash_command="cd /opt/airflow/olist_dbt && dbt run --profiles-dir /opt/airflow/olist_dbt && dbt test --profiles-dir /opt/airflow/olist_dbt",
    )
    bronze_ingestion >> dbt_transform
