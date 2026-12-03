import pandas as pd

# Load data
customers = pd.read_csv("E:\Ecommerce_Project\Data\customers (2).csv")
products = pd.read_csv("E:\Ecommerce_Project\Data\products (1).csv")
orders = pd.read_csv("E:\Ecommerce_Project\Data\orders (1).csv")



def profile_data(df, name):
    print("\n" + "=" * 50)
    print(f"{name} DATA PROFILE")
    print("=" * 50)

    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())


profile_data(customers, "CUSTOMERS")
profile_data(products, "PRODUCTS")
profile_data(orders, "ORDERS")
