# Day 13 - Apache Airflow

## Learning Objectives

- Install Apache Airflow
- Create DAGs
- Use PythonOperator
- Build a simple ETL pipeline
- Schedule and monitor workflows

---

## DAGs

- hello_world_dag.py
- python_operator_dag.py
- etl_pipeline_dag.py

---

## ETL Pipeline

1. Extract data into `input.csv`
2. Transform salary values (+10%)
3. Load and display transformed data

---

## Installation

```bash
pip install -r requirements.txt
```

---

## Initialize Airflow

```bash
airflow db migrate
```

---

## Create Admin User

```bash
airflow users create \
  --username admin \
  --firstname Admin \
  --lastname User \
  --role Admin \
  --email admin@example.com \
  --password admin123
```

---

## Start Airflow

Terminal 1

```bash
airflow webserver --port 8080
```

Terminal 2

```bash
airflow scheduler
```

---

## Access UI

http://localhost:8080

Username: admin

Password: admin123

---

## Tools & Technologies

- Python
- Apache Airflow
- Pandas
- VS Code
- WSL Ubuntu
