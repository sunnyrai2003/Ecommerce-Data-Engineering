import pandas as pd

customers = pd.read_csv("data/clean_customers.csv")
products = pd.read_csv("data/clean_products.csv")
orders = pd.read_csv("data/clean_orders.csv")


errors = []


# Check Customer ID
if customers["customer_id"].isnull().any():
    errors.append("Customer ID contains NULL values")


# Check Product ID
if products["product_id"].isnull().any():
    errors.append("Product ID contains NULL values")


# Check Product Price
if (products["price"] <= 0).any():
    errors.append("Product price contains invalid values")


# Check Order ID
if orders["order_id"].isnull().any():
    errors.append("Order ID contains NULL values")


# Check Quantity
if (orders["quantity"] <= 0).any():
    errors.append("Order quantity contains invalid values")


# Check Sales Amount
if orders["sales_amount"].isnull().any():
    errors.append("Sales amount contains NULL values")


# Check duplicate Order ID
if orders["order_id"].duplicated().any():
    errors.append("Duplicate Order ID found")


# Final result
if len(errors) == 0:

    print("\n✅ DATA VALIDATION PASSED")
    print("All data quality checks are successful.")

else:

    print("\n❌ DATA VALIDATION FAILED")

    for error in errors:
        print("-", error)
        
