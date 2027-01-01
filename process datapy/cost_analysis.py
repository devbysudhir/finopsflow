import duckdb

# Connect Database
con = duckdb.connect("finopsflow.duckdb")

print("\n========== FINOPSFLOW COST ANALYSIS ==========")

# 1. Database Tables
print("\n--- Database Tables ---")
print(con.execute("SHOW TABLES").fetchdf())

# 2. Combined Billing Records
print("\n--- Combined Billing Records ---")
print(con.execute("""
SELECT COUNT(*) AS total_records
FROM combined_billing
""").fetchdf())

# 3. Combined Billing Sample
print("\n--- Combined Billing Data ---")
print(con.execute("""
SELECT *
FROM combined_billing
LIMIT 10
""").fetchdf())

# 4. Cloud Wise Billing Summary
print("\n--- Cloud Wise Billing Summary ---")
print(con.execute("""
SELECT
    cloud_provider,
    COUNT(*) AS total_records,
    ROUND(SUM(cost), 2) AS total_cost
FROM combined_billing
GROUP BY cloud_provider
ORDER BY cloud_provider
""").fetchdf())

# 5. Service Wise Billing Summary
print("\n--- Combined Billing Summary ---")
print(con.execute("""
SELECT
    cloud_provider,
    service,
    COUNT(*) AS total_records,
    ROUND(SUM(cost), 2) AS total_cost,
    ROUND(AVG(cost), 2) AS average_cost
FROM combined_billing
GROUP BY cloud_provider, service
ORDER BY cloud_provider, total_cost DESC
""").fetchdf())

# 6. Daily Cloud Cost
print("\n--- Daily Cloud Cost ---")
print(con.execute("""
SELECT
    billing_date,
    cloud_provider,
    ROUND(SUM(cost), 2) AS daily_cost
FROM combined_billing
GROUP BY billing_date, cloud_provider
ORDER BY billing_date
LIMIT 20
""").fetchdf())

# 7. Active Users Summary
print("\n--- Active Users Summary ---")
print(con.execute("""
SELECT
    service,
    COUNT(*) AS total_records,
    SUM(active_users) AS total_users,
    ROUND(AVG(active_users), 2) AS average_users
FROM daily_active_users
GROUP BY service
ORDER BY service
""").fetchdf())

# 8. Overall Cloud Cost
print("\n--- Overall Cloud Cost ---")
print(con.execute("""
SELECT
    ROUND(SUM(cost), 2) AS total_cloud_cost
FROM combined_billing
""").fetchdf())

print("\n========== ANALYSIS COMPLETED ==========")

# Close Database
con.close()