import pandas as pd

customers = pd.read_csv("data/customers.csv")
products = pd.read_csv("data/products.csv")
orders = pd.read_csv("data/orders.csv")

print("CUSTOMERS")
print(customers.info())
print(customers.isnull().sum())
print("Duplicates:", customers.duplicated().sum())

print("\nPRODUCTS")
print(products.info())
print(products.isnull().sum())
print("Duplicates:", products.duplicated().sum())

print("\nORDERS")
print(orders.info())
print(orders.isnull().sum())
print("Duplicates:", orders.duplicated().sum())
