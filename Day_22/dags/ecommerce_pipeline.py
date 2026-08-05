from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

default_args = {
    "owner": "Roshani",
    "start_date": datetime(2026, 8, 5),
    "retries": 1
}

with DAG(
    dag_id="ecommerce_etl_pipeline",
    default_args=default_args,
    schedule="@daily",
    catchup=False,
    description="E-Commerce Analytics ETL Pipeline"
) as dag:

    extract_products = BashOperator(
        task_id="extract_products",
        bash_command="python scripts/extract_products.py"
    )

    extract_sales = BashOperator(
        task_id="extract_sales",
        bash_command="python scripts/extract_sales.py"
    )

    transform = BashOperator(
        task_id="transform_data",
        bash_command="python scripts/transform.py"
    )

    load = BashOperator(
        task_id="load_data",
        bash_command="python scripts/load.py"
    )

    quality = BashOperator(
        task_id="quality_checks",
        bash_command="python scripts/quality_checks.py"
    )

    (
        extract_products
        >> extract_sales
        >> transform
        >> load
        >> quality
    )