import pyarrow.parquet as pq

table = pq.read_table("data/raw/yellow_tripdata_2023-01.parquet")

schema = table.schema
print(schema)

column_array = table["VendorID"]
print(column_array)