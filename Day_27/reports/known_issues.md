# Known Issues

## 1. Database Dependency

The pipeline requires PostgreSQL to be running.

## 2. Database Configuration

Database credentials must be configured before running the load
and incremental-load scripts.

## 3. Large Dataset Memory

Loading extremely large CSV files directly into pandas can consume
significant memory.

Chunk processing should be used for very large datasets.

## 4. Parallel Processing

Parallel processing may not improve performance for small datasets
because of thread management overhead.

## 5. Test Environment

Performance results depend on:

- CPU
- RAM
- Disk speed
- PostgreSQL configuration
- Dataset size

Therefore, performance results may vary between machines.