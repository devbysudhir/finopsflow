import csv
import random
from datetime import date, timedelta

ROWS = 1000

services = ["EC2", "S3", "RDS"]

with open("daily_active_users.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "date",
        "service",
        "active_users"
    ])

    start_date = date(2026, 12, 1)

    for i in range(ROWS):
        day = start_date + timedelta(days=i % 31)
        service = random.choice(services)
        active_users = random.randint(100, 1000)

        writer.writerow([
            day,
            service,
            active_users
        ])

print("Daily Active Users Dataset created successfully!")
import duckdb

con = duckdb.connect("finopsflow.duckdb")

con.execute("""
CREATE OR REPLACE TABLE daily_active_users AS
SELECT *
FROM read_csv_auto('daily_active_users.csv')
""")

result = con.execute("""
SELECT * FROM daily_active_users LIMIT 5
""").fetchdf()

print(result)

con.close()
con = duckdb.connect("finopsflow.duckdb")

print("Total Active Users Records:")
print(con.execute("""
SELECT COUNT(*) FROM daily_active_users
""").fetchone())

print(con.execute("""
SELECT service, SUM(active_users)
FROM daily_active_users
GROUP BY service
""").fetchdf())

con.close()
