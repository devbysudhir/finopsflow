# FinOpsFlow

Cloud Cost Intelligence and Unit Economics Engine.

## Goal
Bring AWS and Azure billing data into one
format and show where the money is spent.

## Current progress
- Mock AWS and Azure billing data (100,000 rows each)
- Save data to Parquet using DuckDB
- Map both providers to FOCUS-style columns
- Calculate compute and database cost per active user

## Tech stack
Python, DuckDB, Parquet

## Next
- Run dbt models
- Fix and publish the dashboard
- Add anomaly detection and Sankey diagram