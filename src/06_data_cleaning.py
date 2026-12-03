import pandas as pd

# Read raw data
customers = pd.read_csv("E:\Ecommerce_Project\Data\customers (2).csv")
products = pd.read_csv("E:\Ecommerce_Project\Data\products (1).csv")
orders = pd.read_csv("E:\Ecommerce_Project\Data\orders (1).csv")


# -----------------------------
# CUSTOMER CLEANING
# -----------------------------

customers = customers.drop_duplicates()

customers["customer_id"] = customers["customer_id"].str.strip()
customers["name"] = customers["name"].str.strip()
customers["email"] = customers["email"].str.strip()
customers["city"] = customers["city"].str.strip()


# -----------------------------
# PRODUCT CLEANING
# -----------------------------

products = products.drop_duplicates()

products["product_id"] = products["product_id"].str.strip()
products["product_name"] = products["product_name"].str.strip()
products["category"] = products["category"].str.strip()

products["price"] = pd.to_numeric(
    products["price"],
    errors="coerce"
)


# -----------------------------
# ORDER CLEANING
# -----------------------------

orders = orders.drop_duplicates()

orders["order_id"] = orders["order_id"].str.strip()
orders["customer_id"] = orders["customer_id"].str.strip()
orders["product_id"] = orders["product_id"].str.strip()

orders["order_date"] = pd.to_datetime(
    orders["order_date"],
    errors="coerce"
)

orders["quantity"] = pd.to_numeric(
    orders["quantity"],
    errors="coerce"
)


# Remove invalid records
orders = orders.dropna(
    subset=[
        "order_id",
        "customer_id",
        "product_id",
        "order_date",
        "quantity"
    ]
)


# Quantity should be greater than 0
orders = orders[orders["quantity"] > 0]


# -----------------------------
# CALCULATE SALES
# -----------------------------

orders = orders.merge(
    products[["product_id", "price"]],
    on="product_id",
    how="left"
)

orders["sales_amount"] = (
    orders["quantity"] * orders["price"]
)


# -----------------------------
# SAVE CLEAN DATA
# -----------------------------

customers.to_csv(
    "data/clean_customers.csv",
    index=False
)

products.to_csv(
    "data/clean_products.csv",
    index=False
)

orders.to_csv(
    "data/clean_orders.csv",
    index=False
)


print("Data cleaning completed successfully!")
print("Clean files created.")
