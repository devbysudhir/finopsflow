import duckdb

con = duckdb.connect("finopsflow.duckdb")

# Export Cost Per User
con.execute("""
COPY cost_per_user
TO 'cost_per_user.csv'
(HEADER, DELIMITER ',')
""")

# Export Combined Billing
con.execute("""
COPY combined_billing
TO 'combined_billing.csv'
(HEADER, DELIMITER ',')
""")

# Export Service Summary
con.execute("""
COPY (
    SELECT
        service,
        ROUND(SUM(total_cost), 2) AS total_cost,
        SUM(total_users) AS total_user_days,
        ROUND(
            SUM(total_cost) / NULLIF(SUM(total_users), 0),
            4
        ) AS cost_per_user
    FROM cost_per_user
    GROUP BY service
)
TO 'service_summary.csv'
(HEADER, DELIMITER ',')
""")

print("Dashboard files exported successfully!")

con.close()