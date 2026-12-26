import pandas as pd
import duckdb
df=duckdb.connect().execute("SELECT * FROM 'billing_data.parquet'").fetchdf()
print(df)