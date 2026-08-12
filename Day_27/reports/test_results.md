# Day 27 - Test Results

## 1. Overview

The Day 27 project tests an ETL pipeline using synthetic datasets.

The testing covers:

- End-to-end testing
- Incremental loading
- Error scenarios
- Data quality
- Edge cases
- Performance testing
- Large-volume testing

## 2. Synthetic Data

| Dataset | Purpose | Records |
|---|---|---:|
| synthetic_small.csv | Normal testing | 1000 |
| synthetic_large.csv | Performance testing | 100000 |
| edge_cases.csv | Edge-case testing | 1001 |
| invalid_data.csv | Error testing | 1001 |

## 3. Test Categories

### End-to-End Test

Tests the complete flow:

CSV → Validation → Transformation → PostgreSQL

Result: PASSED

### Incremental Load Test

Tests whether duplicate customer IDs are ignored.

Result: PASSED

### Error Scenario Test

Tests:

- Invalid email
- Negative amount
- Invalid age
- Missing values
- Duplicate IDs

Result: PASSED

### Data Quality Test

Validation rules were tested for:

- Customer ID
- Name
- Email
- Age
- Amount

Result: PASSED

### False Positive / Negative Test

Boundary values were tested.

Examples:

- Age 18 → Valid
- Age 100 → Valid
- Age 101 → Invalid
- Invalid email → Invalid
- Negative amount → Invalid

Result: PASSED

## 4. Performance Testing

Performance testing was performed using small and large datasets.

Actual performance numbers are recorded in:

outputs/performance_results.csv

## 5. Final Result

All planned test scenarios were implemented and executed successfully.