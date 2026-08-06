# Day 23 - Multi-Source Data Ingestion Pipeline

## Objective

Build a data ingestion pipeline that collects data from multiple sources and stores it in a staging area.

## Features

- Collect data from 3 public APIs
- Web scraping using BeautifulSoup
- CSV, Excel, and JSON file processing
- PostgreSQL database extraction
- Incremental loading
- Centralized logging
- Error handling
- Staging area for raw data

## Technologies

- Python
- Requests
- BeautifulSoup
- Pandas
- SQLAlchemy
- PostgreSQL
- Logging

## Project Structure

api/
database/
file_processing/
scraping/
pipeline/
config/
utils/
staging/
logs/

## Install

```bash
pip install -r requirements.txt
```

## Run

```bash
python pipeline/ingestion_pipeline.py
```

## Outputs

- API JSON files
- Scraped CSV
- Processed CSV files
- Database extracts
- Pipeline logs