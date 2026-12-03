import pandas as pd

customers = pd.read_csv("E:\Ecommerce_Project\Data\customers (2).csv")
products = pd.read_csv("E:\Ecommerce_Project\Data\products (1).csv")
orders = pd.read_csv("E:\Ecommerce_Project\Data\orders (1).csv")


errors = []

# Check order_id
if orders["order_id"].isnull().any():
    errors.append("Missing order_id")

# Check customer_id
if orders["customer_id"].isnull().any():
    errors.append("Missing customer_id")

# Check product_id
if orders["product_id"].isnull().any():
    errors.append("Missing product_id")

# Check quantity
if (orders["quantity"] <= 0).any():
    errors.append("Invalid quantity")

# Check product price
if (products["price"] <= 0).any():
    errors.append("Invalid product price")

if errors:
    print("DATA VALIDATION FAILED")

    for error in errors:
        print("-", error)
else:
    print("DATA VALIDATION PASSED")
