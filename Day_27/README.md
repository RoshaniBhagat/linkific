# Day 27 - Synthetic Data & Testing

## Objective

This project implements synthetic data generation, ETL pipeline
testing, data-quality validation, performance testing and pipeline
optimization.

## Project Components

### Synthetic Data Generation

Synthetic datasets are generated using Faker, Pandas and NumPy.

Datasets include:

- Normal data
- Edge cases
- Invalid data
- Large-volume data

### Pipeline Testing

The following tests are implemented:

- End-to-end testing
- Incremental load testing
- Error scenario testing
- Performance testing

### Data Quality

Validation rules check:

- Customer ID
- Name
- Email
- Age
- Amount


## Technologies

- Python
- Pandas
- NumPy
- PostgreSQL
- Pytest
- Faker

## Running the Project

### 1. Install dependencies

```bash
pip install -r requirements.txt