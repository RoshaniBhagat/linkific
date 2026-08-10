from datetime import datetime, timedelta
from pathlib import Path
import sys

from airflow.sdk import DAG
from airflow.providers.standard.operators.python import PythonOperator


# --------------------------------------------------
# PROJECT PATH
# --------------------------------------------------

BASE_DIR = Path("/mnt/c/Users/naikm/Desktop/linkific-Tasks/Day_26")
SCRIPTS_DIR = BASE_DIR / "scripts"

sys.path.insert(0, str(SCRIPTS_DIR))


# --------------------------------------------------
# IMPORT FUNCTIONS
# --------------------------------------------------

from extract import extract_data
from transform import transform_data
from load import load_data
from quality_check import quality_check


# --------------------------------------------------
# FAILURE CALLBACK
# --------------------------------------------------

def task_failure_callback(context):
    task_instance = context.get("task_instance")

    print(
        f"ALERT: Task failed - "
        f"{task_instance.task_id}"
    )

    print(
        f"DAG: {task_instance.dag_id}"
    )

    print(
        f"Execution date: "
        f"{context.get('logical_date')}"
    )


# --------------------------------------------------
# DEFAULT ARGUMENTS
# --------------------------------------------------

default_args = {
    "owner": "data_engineering",
    "retries": 2,
    "retry_delay": timedelta(minutes=2),
    "depends_on_past": False,
    "email_on_failure": False,
    "email_on_retry": False,
}


# --------------------------------------------------
# DAG DEFINITION
# --------------------------------------------------

with DAG(
    dag_id="complete_etl_pipeline",

    description="""
    Complete ETL pipeline demonstrating:
    Extract, Transform, Load, Data Quality,
    Scheduling, Monitoring, Retries and Failure Handling.
    """,

    start_date=datetime(2026, 8, 10),

    schedule="0 9 * * *",

    catchup=False,

    default_args=default_args,

    tags=[
        "day26",
        "etl",
        "data-engineering",
        "learning"
    ],

    on_failure_callback=task_failure_callback,

    doc_md="""
    # Complete ETL Pipeline

    ## Purpose

    This DAG demonstrates a complete data engineering
    workflow using Apache Airflow.

    ## Pipeline

    Extract → Transform → Load → Quality Check

    ## Schedule

    Runs every day at 9:00 AM.

    ## Failure Handling

    - Each task retries twice.
    - Retry delay is 2 minutes.
    - Failure callback logs task failure information.

    ## Data Quality

    The quality check validates:

    - Required columns
    - Null values
    - Age range
    - Purchase amount
    - Duplicate customer IDs
    - Empty output
    """,
) as dag:

    # --------------------------------------------------
    # EXTRACT
    # --------------------------------------------------

    extract_task = PythonOperator(
        task_id="extract_data",
        python_callable=extract_data,

        doc_md="""
        ### Extract Task

        Reads the source CSV file and creates
        an extracted dataset.
        """,

        execution_timeout=timedelta(minutes=5),
    )


    # --------------------------------------------------
    # TRANSFORM
    # --------------------------------------------------

    transform_task = PythonOperator(
        task_id="transform_data",
        python_callable=transform_data,

        doc_md="""
        ### Transform Task

        Performs:

        - Missing value handling
        - Type conversion
        - Business filtering
        - Customer categorization
        """,

        execution_timeout=timedelta(minutes=5),
    )


    # --------------------------------------------------
    # LOAD
    # --------------------------------------------------

    load_task = PythonOperator(
        task_id="load_data",
        python_callable=load_data,

        doc_md="""
        ### Load Task

        Loads the transformed data into
        the final output dataset.
        """,

        execution_timeout=timedelta(minutes=5),
    )


    # --------------------------------------------------
    # DATA QUALITY
    # --------------------------------------------------

    quality_check_task = PythonOperator(
        task_id="quality_check",
        python_callable=quality_check,

        doc_md="""
        ### Data Quality Task

        Validates:

        - Required columns
        - Null values
        - Age values
        - Purchase amounts
        - Duplicate customer IDs
        - Empty dataset
        """,

        execution_timeout=timedelta(minutes=5),
    )


    # --------------------------------------------------
    # DEPENDENCIES
    # --------------------------------------------------

    extract_task >> transform_task >> load_task >> quality_check_task