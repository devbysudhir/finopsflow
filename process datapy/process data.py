import pandas as pd
import duckdb
data = pd.DataFrame({'provider': ['AWS', 'Azure', 'GCP'], 'cost': [100, 200, 150]})
# Connect to DuckDB and register data
conn = duckdb.connect()
conn.register('data', data)
conn.execute("COPY (SELECT * FROM data) TO 'billing_data.parquet' (FORMAT PARQUET);")
print ("Data process and saved to parquest")
#TODO: Add detailed logging for data pipeline
print("Data processing complete, proceeding to save oarquest")
