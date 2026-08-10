# Day 26 – Airflow DAG & Orchestration

## Overview

This task focuses on building and managing a complete **Apache Airflow DAG** for an ETL pipeline. The pipeline performs data extraction, transformation, loading, and data quality checks while also demonstrating scheduling, monitoring, logging, retries, and failure handling.


## Tasks Covered

### 1. DAG Structure

The pipeline is designed with the following tasks:

* **Extract** – Extract data from the input source.
* **Transform** – Clean and transform the extracted data.
* **Load** – Load the transformed data into the destination.
* **Quality Check** – Validate the loaded data.

### 2. DAG Implementation

The Airflow DAG includes:

* DAG definition
* Individual ETL tasks
* Task dependencies
* Schedule configuration
* Task execution and testing

The basic pipeline flow is:

**Extract → Transform → Load → Quality Check**

### 3. Scheduling

The DAG is configured to run automatically according to the defined schedule.

Airflow's scheduler is responsible for triggering the pipeline at the scheduled time.

### 4. Monitoring

Airflow provides monitoring through its web interface.

The following are monitored:

* Task success and failure
* Task execution status
* Execution duration
* Task logs
* Data quality results
* Pipeline runs

### 5. Failure Handling

Failure handling is implemented using:

* Task retries
* Retry delays
* Failure callbacks
* Error logging
* Data quality validation

If a task fails, Airflow can automatically retry the task based on the configured retry settings.

### 6. Optimization

The pipeline can be optimized using:

* Parallel task execution where dependencies allow
* Appropriate resource allocation
* Efficient Python processing
* Proper task dependencies
* Logging and performance monitoring

### 7. Documentation

The DAG and its tasks are documented to describe:

* Pipeline purpose
* Task responsibilities
* Task dependencies
* Schedule
* Failure handling
* Data quality checks

## Pipeline Flow

```text
             ┌───────────┐
             │  Extract  │
             └─────┬─────┘
                   │
             ┌─────▼─────┐
             │ Transform │
             └─────┬─────┘
                   │
             ┌─────▼─────┐
             │    Load   │
             └─────┬─────┘
                   │
             ┌─────▼────────┐
             │ Quality Check│
             └──────────────┘
```

## Technologies Used

* **Apache Airflow 3.0.6**
* **Python**
* **WSL / Ubuntu**
* **VS Code**
* **CSV / File-based data**
* **Git & GitHub**

## Execution

Activate the Airflow virtual environment:

```bash
source ~/airflow_env/bin/activate
```

Navigate to the project directory:

```bash
cd /mnt/c/Users/naikm/Desktop/linkific-Tasks/Day_26
```

Start Airflow:

```bash
airflow standalone
```

Open the Airflow web interface in the browser and monitor the DAG execution.

## Testing

The DAG can be tested by:

1. Checking whether the DAG appears in the Airflow UI.
2. Triggering the DAG manually.
3. Checking each task's status.
4. Opening task logs.
5. Verifying the output data.
6. Testing retry and failure handling.
7. Checking the quality-check results.

## Deliverables

* Complete Airflow DAG
* Scheduled ETL pipeline
* Extract, Transform, Load and Quality Check tasks
* Task dependencies
* Monitoring and logging
* Failure handling and retry configuration
* Data quality validation
* DAG documentation


