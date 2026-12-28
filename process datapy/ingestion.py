import csv
import random
import duckdb

ROWS = 100000

def make_file(name, header, services):
    with open(name + ".csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        for i in range(ROWS):
            day = f"2026-12-{random.randint(1, 26):02d}"
            cost = round(random.uniform(1, 100), 2)
            service = random.choice(services)
            writer.writerow([day, "acc-1", service, cost])
    duckdb.sql(f"COPY (SELECT * FROM '{name}.csv') "
               f"TO '{name}.parquet' (FORMAT PARQUET)")
    print(name, "done")

make_file("aws_billing",
          ["lineItem/UsageStartDate", "lineItem/UsageAccountId",
           "product/ProductName", "lineItem/UnblendedCost"],
          ["EC2", "S3", "RDS"])

make_file("azure_billing",
          ["Date", "SubscriptionId",
           "MeterCategory", "CostInBillingCurrency"],
          ["Virtual Machines", "Storage", "SQL Database"])
