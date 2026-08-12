# Day 27 - Performance Report

## 1. Objective

The objective of performance testing was to identify bottlenecks
and optimize the ETL pipeline.

## 2. Test Datasets

The following datasets were tested:

- 1,000 records
- 100,000 records

## 3. Metrics

The following metrics were measured:

- Extraction time
- Validation time
- Transformation time
- Total processing time
- Number of valid records
- Number of invalid records

## 4. Performance Results

Results are available in:

outputs/performance_results.csv

## 5. Bottleneck Analysis

The pipeline was divided into:

1. Extract
2. Validate
3. Transform
4. Load

The timing results were compared to identify the slowest stage.

## 6. Optimization Techniques

The following techniques were implemented:

### Database Indexing

Indexes were created on:

- email
- city
- amount

### Duplicate Prevention

PostgreSQL ON CONFLICT was used to avoid duplicate records.

### Chunk Processing

Large datasets can be processed using pandas chunksize.

### Parallel Processing

ThreadPoolExecutor was implemented for parallel transformation.

### Bulk Loading

For production workloads, PostgreSQL COPY or execute_values
can be used instead of row-by-row inserts.

