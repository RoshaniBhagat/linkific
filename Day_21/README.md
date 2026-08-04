## Overview

This project demonstrates a complete data collection and integration pipeline using Python. Data is collected from multiple heterogeneous sources, converted into different formats, integrated into a unified dataset, and loaded into a PostgreSQL data warehouse.

## Technologies Used

* Python
* Pandas
* Requests
* SQLAlchemy
* PostgreSQL
* SQLite
* BeautifulSoup
* XML (ElementTree)
* PyArrow
* FastAvro

## Data Sources

The pipeline collects data from:

* REST APIs (Users, Posts, Comments)
* SQLite Database
* PostgreSQL Database
* CSV files
* JSON files
* Excel files
* XML files
* Web Scraping
* FTP Server

## Features

* Collect data from multiple APIs
* Read data from SQLite and PostgreSQL
* Process CSV, JSON, Excel, XML, Parquet, and Avro files
* Perform web scraping
* Connect to an FTP server
* Convert between different file formats
* Perform schema mapping
* Merge datasets using common keys
* Track data lineage through logging
* Load integrated data into PostgreSQL

## Pipeline Workflow

1. Collect data from APIs
2. Read data from databases
3. Process files in multiple formats
4. Scrape web data
5. Access FTP data
6. Convert data formats
7. Perform schema mapping
8. Merge datasets
9. Generate integrated dataset
10. Load data into PostgreSQL
11. Record execution logs

## How to Run

1. Install the required packages:

```bash
pip install -r requirements.txt
```

2. Configure PostgreSQL credentials in `config.py`.

3. Run the pipeline:

```bash
python pipeline.py
```

## Output

After execution, the project generates:

* Raw collected datasets
* Processed datasets
* Integrated warehouse dataset
* PostgreSQL warehouse table
* Pipeline execution logs

