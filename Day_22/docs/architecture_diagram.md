                           E-Commerce Analytics Platform

                 +--------------------------------------+
                 |        Data Sources (APIs)           |
                 |--------------------------------------|
                 | FakeStore API | DummyJSON API        |
                 +-------------------+------------------+
                                     |
                                     |
                                     v
                     +-------------------------------+
                     |     Python Extraction         |
                     | extract_products.py           |
                     | extract_sales.py              |
                     +---------------+---------------+
                                     |
                                     v
                     +-------------------------------+
                     |        Raw Data Storage        |
                     |     data/raw/*.csv            |
                     +---------------+---------------+
                                     |
                                     v
                     +-------------------------------+
                     |      Data Transformation       |
                     |      transform.py             |
                     +---------------+---------------+
                                     |
                                     v
                     +-------------------------------+
                     |     Processed Data Storage     |
                     |  data/processed/*.csv         |
                     +---------------+---------------+
                                     |
                                     v
                     +-------------------------------+
                     | PostgreSQL Data Warehouse      |
                     | dim_products                  |
                     | dim_customers                 |
                     | fact_sales                    |
                     +---------------+---------------+
                                     |
                                     v
                     +-------------------------------+
                     | Data Quality Checks           |
                     | quality_checks.py             |
                     +---------------+---------------+
                                     |
                                     v
                     +-------------------------------+
                     | Apache Airflow               |
                     | ETL Orchestration            |
                     +---------------+---------------+
                                     |
                                     v
                     +-------------------------------+
                     | Power BI Dashboard           |
                     +-------------------------------+