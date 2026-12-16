from datetime import datetime
from ETL.extract import extract_product, extract_user
from ETL.transform import transform_product, transform_user 
from ETL.load import load_to_csv, load_to_sql 


print(f"{datetime.now()} Starting ETL process")

print(f"{datetime.now()} Extracting...")
product_data = extract_product()
print(f"{datetime.now()} Extracted Product Data")
user_data = extract_user()
print(f"{datetime.now()} Extracted User Data")

print(f"{datetime.now()} Transforming...")
product_data = transform_product(product_data)
print(f"{datetime.now()} Transformed Product Data")
user_data = transform_user(user_data)
print(f"{datetime.now()} Transformed User Data")

print(f"{datetime.now()} Loading...")
load_to_csv(product_data)
print(f"{datetime.now()} Loaded Product Data to CSV")
load_to_sql(user_data)
print(f"{datetime.now()} Loaded User Data to SQL")

print(f"{datetime.now()} All Done!")