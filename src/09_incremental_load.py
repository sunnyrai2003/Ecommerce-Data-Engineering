import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from getpass import getpass

# PostgreSQL connection
DB_USER = ""
DB_HOST = ""
DB_PORT = 
DB_NAME = "ecommerce_dw"

DB_PASSWORD = getpass("Enter PostgreSQL password: ")

connection_url = URL.create(
    "postgresql+psycopg2",
    username="",
    password="",
    host="",
    port=,
    database="ecommerce_dw"
)

engine = create_engine(connection_url)

# Read cleaned orders
orders = pd.read_csv("data/clean_orders.csv")

# Get existing order IDs from PostgreSQL
query = "SELECT order_id FROM orders"

existing_orders = pd.read_sql(query, engine)

# Find new orders
new_orders = orders[
    ~orders["order_id"].isin(existing_orders["order_id"])
]

print("Total orders in file:", len(orders))
print("Existing orders:", len(existing_orders))
print("New orders:", len(new_orders))

# Load only new orders
if len(new_orders) > 0:

    new_orders.to_sql(
        "orders",
        engine,
        if_exists="append",
        index=False
    )

    print("✅ New orders loaded successfully!")

else:

    print("ℹ️ No new orders found.")
