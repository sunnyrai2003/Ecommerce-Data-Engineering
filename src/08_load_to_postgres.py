
import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from getpass import getpass

# 1. Database details
DB_USER = "postgres"
DB_HOST = "localhost"
DB_PORT = 5433
DB_NAME = "ecommerce_dw"

DB_PASSWORD = getpass("Enter PostgreSQL password: ")

# 2. PostgreSQL connection
connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username="",
    password="",
    host=DB_HOST,
    port=,
    database="ecommerce_dw"
)

engine = create_engine(connection_url)

try:
    # 3. Read cleaned CSV files
    customers = pd.read_csv(
        r"E:\Ecommerce_Project\Data\clean_customers.csv"
    )

    products = pd.read_csv(
        r"E:\Ecommerce_Project\Data\clean_products.csv"
    )

    orders = pd.read_csv(
        r"E:\Ecommerce_Project\Data\clean_orders.csv"
    )

    print("All CSV files read successfully!")

    # 4. Add product price only if missing
    if "price" not in orders.columns:

        orders = orders.merge(
            products[["product_id", "price"]],
            on="product_id",
            how="left"
        )

    # 5. Calculate sales amount only if missing
    if "sales_amount" not in orders.columns:

        orders["sales_amount"] = (
            orders["quantity"] * orders["price"]
        )

    # Check missing prices
    if orders["price"].isnull().any():
        raise ValueError("Some orders have missing product prices!")

    # 6. Load Customers
    with engine.begin() as connection:

        for _, row in customers.iterrows():

            connection.execute(
                text("""
                    INSERT INTO customers
                    (customer_id, name, email, city)
                    VALUES
                    (:customer_id, :name, :email, :city)
                    ON CONFLICT (customer_id)
                    DO NOTHING
                """),
                {
                    "customer_id": row["customer_id"],
                    "name": row["name"],
                    "email": row["email"],
                    "city": row["city"]
                }
            )

    print("Customers loaded successfully!")

    # 7. Load Products
    with engine.begin() as connection:

        for _, row in products.iterrows():

            connection.execute(
                text("""
                    INSERT INTO products
                    (product_id, product_name, category, price)
                    VALUES
                    (:product_id, :product_name, :category, :price)
                    ON CONFLICT (product_id)
                    DO NOTHING
                """),
                {
                    "product_id": row["product_id"],
                    "product_name": row["product_name"],
                    "category": row["category"],
                    "price": row["price"]
                }
            )

    print("Products loaded successfully!")

    # 8. Load Orders
    with engine.begin() as connection:

        for _, row in orders.iterrows():

            connection.execute(
                text("""
                    INSERT INTO orders
                    (
                        order_id, customer_id, product_id,
                        order_date, quantity, price, sales_amount
                    )
                    VALUES
                    (
                        :order_id, :customer_id, :product_id,
                        :order_date, :quantity, :price, :sales_amount
                    )
                    ON CONFLICT (order_id)
                    DO NOTHING
                """),
                {
                    "order_id": row["order_id"],
                    "customer_id": row["customer_id"],
                    "product_id": row["product_id"],
                    "order_date": row["order_date"],
                    "quantity": row["quantity"],
                    "price": row["price"],
                    "sales_amount": row["sales_amount"]
                }
            )

    print("Orders loaded successfully!")

    # 9. Final result
    print("\n================================")
    print("DATA LOAD COMPLETED SUCCESSFULLY!")
    print("================================")

    print("Customers:", len(customers))
    print("Products:", len(products))
    print("Orders:", len(orders))

except Exception as e:
    print("Loading Error:", e)

finally:
    engine.dispose()
