import duckdb

con = duckdb.connect("finopsflow.duckdb")

# AWS Billing Data
con.execute("""
CREATE OR REPLACE TABLE aws_billing AS
SELECT
    CAST("lineItem/UsageStartDate" AS DATE) AS billing_date,
    "lineItem/UsageAccountId" AS account_id,
    "product/ProductName" AS service,
    "lineItem/UnblendedCost" AS cost,
    'AWS' AS cloud_provider
FROM read_csv_auto('aws_billing.csv')
""")

# Azure Billing Data
con.execute("""
CREATE OR REPLACE TABLE azure_billing AS
SELECT
    CAST(Date AS DATE) AS billing_date,
    SubscriptionId AS account_id,
    MeterCategory AS service,
    CostInBillingCurrency AS cost,
    'Azure' AS cloud_provider
FROM read_csv_auto('azure_billing.csv')
""")

# Combine AWS and Azure
con.execute("""
CREATE OR REPLACE TABLE combined_billing AS
SELECT * FROM aws_billing
UNION ALL
SELECT * FROM azure_billing
""")

# Show Combined Billing
print("\n--- Combined Billing Data ---")
print(con.execute("""
SELECT *
FROM combined_billing
LIMIT 10
""").fetchdf())

# Cloud Wise Total Cost
print("\n--- Cloud Wise Total Cost ---")
print(con.execute("""
SELECT
    cloud_provider,
    COUNT(*) AS total_records,
    ROUND(SUM(cost), 2) AS total_cost
FROM combined_billing
GROUP BY cloud_provider
""").fetchdf())

con.close()