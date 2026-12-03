import pandas as pd

customers = pd.read_csv("E:\Ecommerce_Project\Data\customers (2).csv")
products = pd.read_csv("E:\Ecommerce_Project\Data\products (1).csv")
orders = pd.read_csv("E:\Ecommerce_Project\Data\orders (1).csv")

# Remove duplicate records
customers = customers.drop_duplicates()
products = products.drop_duplicates()
orders = orders.drop_duplicates()

# Remove extra spaces
customers["name"] = customers["name"].str.strip()
customers["email"] = customers["email"].str.strip()
customers["city"] = customers["city"].str.strip()

products["product_name"] = products["product_name"].str.strip()
products["category"] = products["category"].str.strip()

# Convert date
orders["order_date"] = pd.to_datetime(orders["order_date"])

# Make sure quantity is integer
orders["quantity"] = orders["quantity"].astype(int)

# Calculate order amount
orders = orders.merge(
    products[["product_id", "price"]],
    on="product_id",
    how="left"
)

orders["sales_amount"] = orders["quantity"] * orders["price"]

print(orders)
