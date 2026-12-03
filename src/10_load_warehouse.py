import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from getpass import getpass

# Database details
DB_USER = ""
DB_HOST = ""
DB_PORT = 
DB_NAME = "ecommerce_dw"

# PostgreSQL password
DB_PASSWORD = getpass("Enter PostgreSQL password: ")

# PostgreSQL connection
connection_url = URL.create(
    "postgresql+psycopg2",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME
)

engine = create_engine(connection_url)

print("Starting Data Warehouse load...")

# Step 1: Create warehouse tables
with open("sql/warehouse.sql", "r") as file:
    create_sql = file.read()

# Step 2: Load data into warehouse tables
with open("sql/load_warehouse.sql", "r") as file:
    load_sql = file.read()

# Execute both SQL files
with engine.begin() as connection:

    connection.exec_driver_sql(create_sql)

    print("Warehouse tables created successfully!")

    connection.exec_driver_sql(load_sql)

    print("Warehouse data loaded successfully!")

print("Data Warehouse completed!")
print("dim_customer")
print("dim_product")
print("dim_date")
print("fact_sales")
