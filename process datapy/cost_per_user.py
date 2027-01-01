import duckdb

con = duckdb.connect("finopsflow.duckdb")

# 1. Map AWS and Azure services
con.execute("""
CREATE OR REPLACE TABLE mapped_billing AS

SELECT
    billing_date,
    CASE
        WHEN LOWER(service) IN ('ec2', 'virtual machines')
            THEN 'EC2'
        WHEN LOWER(service) IN ('rds', 'sql database')
            THEN 'RDS'
        WHEN LOWER(service) IN ('s3', 'storage')
            THEN 'S3'
        ELSE service
    END AS service,
    cloud_provider,
    cost
FROM combined_billing
""")

# 2. Aggregate Billing by Date and Service
con.execute("""
CREATE OR REPLACE TABLE daily_cloud_cost AS
SELECT
    billing_date,
    service,
    ROUND(SUM(cost), 2) AS total_cost
FROM mapped_billing
GROUP BY billing_date, service
""")

# 3. Aggregate Active Users
con.execute("""
CREATE OR REPLACE TABLE daily_users_summary AS
SELECT
    CAST(date AS DATE) AS usage_date,
    service,
    SUM(active_users) AS total_users
FROM daily_active_users
GROUP BY CAST(date AS DATE), service
""")

# 4. Calculate Cost Per User
con.execute("""
CREATE OR REPLACE TABLE cost_per_user AS
SELECT
    c.billing_date,
    c.service,
    c.total_cost,
    u.total_users,
    ROUND(
        c.total_cost / NULLIF(u.total_users, 0),
        4
    ) AS cost_per_user
FROM daily_cloud_cost c
INNER JOIN daily_users_summary u
    ON c.billing_date = u.usage_date
    AND c.service = u.service
""")

# 5. Show Daily Cost Per User
print("\n--- Daily Cost Per User ---")
print(con.execute("""
SELECT *
FROM cost_per_user
ORDER BY billing_date, service
LIMIT 20
""").fetchdf())

# 6. Service Wise Cost Per User
print("\n--- Service Wise Cost Per User ---")
print(con.execute("""
SELECT
    service,
    SUM(total_cost) AS total_cost,
    SUM(total_users) AS total_users,
    ROUND(
        SUM(total_cost) / NULLIF(SUM(total_users), 0),
        4
    ) AS cost_per_user
FROM cost_per_user
GROUP BY service
ORDER BY service
""").fetchdf())

# 7. Check Unmatched Billing Records
print("\n--- Billing Records Without Active Users ---")
print(con.execute("""
SELECT COUNT(*) AS unmatched_records
FROM daily_cloud_cost c
LEFT JOIN daily_users_summary u
    ON c.billing_date = u.usage_date
    AND c.service = u.service
WHERE u.usage_date IS NULL
""").fetchdf())

print("\n--- COST ANALYSIS COMPLETED ---")

con.close()