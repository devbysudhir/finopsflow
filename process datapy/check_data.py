import duckdb

# Connect to Database
con = duckdb.connect("finopsflow.duckdb")

print("\n========== FINOPSFLOW DATA CHECK ==========")

# 1. Database Tables
print("\n--- Database Tables ---")
print(con.execute("SHOW TABLES").fetchdf())

# 2. Active Users Total Records
print("\n--- Active Users Total Records ---")
print(con.execute("""
SELECT COUNT(*) AS total_records
FROM daily_active_users
""").fetchdf())

# 3. Active Users Data
print("\n--- Active Users Data ---")
print(con.execute("""
SELECT *
FROM daily_active_users
LIMIT 10
""").fetchdf())

# 4. Service Wise Active Users
print("\n--- Service Wise Active Users ---")
print(con.execute("""
SELECT
    service,
    COUNT(*) AS total_records,
    SUM(active_users) AS total_users,
    ROUND(AVG(active_users), 2) AS avg_users
FROM daily_active_users
GROUP BY service
ORDER BY service
""").fetchdf())

# 5. AWS Billing Columns
print("\n--- AWS Billing Columns ---")
print(con.execute("""
DESCRIBE
SELECT *
FROM read_csv_auto('aws_billing.csv')
""").fetchdf())

# 6. AWS Billing Sample Data
print("\n--- AWS Billing Sample Data ---")
print(con.execute("""
SELECT *
FROM read_csv_auto('aws_billing.csv')
LIMIT 10
""").fetchdf())

# 7. Azure Billing Columns
print("\n--- Azure Billing Columns ---")
print(con.execute("""
DESCRIBE
SELECT *
FROM read_csv_auto('azure_billing.csv')
""").fetchdf())

# 8. Azure Billing Sample Data
print("\n--- Azure Billing Sample Data ---")
print(con.execute("""
SELECT *
FROM read_csv_auto('azure_billing.csv')
LIMIT 10
""").fetchdf())

# 9. Azure Total Billing
print("\n--- Azure Total Billing ---")
print(con.execute("""
SELECT
    MeterCategory,
    COUNT(*) AS total_records,
    ROUND(SUM(CostInBillingCurrency), 2) AS total_cost
FROM read_csv_auto('azure_billing.csv')
GROUP BY MeterCategory
ORDER BY total_cost DESC
""").fetchdf())

print("\n========== DATA CHECK COMPLETED ==========")
print("\n--- AWS Total Billing ---")

print(con.execute("""
SELECT
    "product/ProductName" AS service,
    COUNT(*) AS total_records,
    ROUND(SUM("lineItem/UnblendedCost"), 2) AS total_cost
FROM read_csv_auto('aws_billing.csv')
GROUP BY "product/ProductName"
ORDER BY total_cost DESC
""").fetchdf())

print("\n--- AWS Grand Total ---")

print(con.execute("""
SELECT
    ROUND(SUM("lineItem/UnblendedCost"), 2) AS total_aws_cost
FROM read_csv_auto('aws_billing.csv')
""").fetchdf())
print("\n--- AWS Total Billing ---")

print(con.execute("""
SELECT
    "product/ProductName" AS service,
    COUNT(*) AS total_records,
    ROUND(SUM("lineItem/UnblendedCost"), 2) AS total_cost
FROM read_csv_auto('aws_billing.csv')
GROUP BY "product/ProductName"
ORDER BY total_cost DESC
""").fetchdf())

print("\n--- AWS Grand Total ---")

print(con.execute("""
SELECT
    ROUND(SUM("lineItem/UnblendedCost"), 2) AS total_aws_cost
FROM read_csv_auto('aws_billing.csv')
""").fetchdf())

# Close Database
con.close()