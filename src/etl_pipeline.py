import pandas as pd

def extract_data():

    customers = pd.read_csv(
        r"E:\Ecommerce_Project\Data\customers (2).csv"
    )

    products = pd.read_csv(
        r"E:\Ecommerce_Project\Data\products (1).csv"
    )

    orders = pd.read_csv(
        r"E:\Ecommerce_Project\Data\orders (1).csv"
    )

    return customers, products, orders


def transform_data(customers, products, orders):

    customers = customers.drop_duplicates()
    products = products.drop_duplicates()
    orders = orders.drop_duplicates()

    customers["name"] = customers["name"].str.strip()
    customers["email"] = customers["email"].str.strip()
    customers["city"] = customers["city"].str.strip()

    products["product_name"] = products["product_name"].str.strip()
    products["category"] = products["category"].str.strip()

    orders["order_date"] = pd.to_datetime(orders["order_date"])

    orders = orders.merge(
        products[["product_id", "price"]],
        on="product_id",
        how="left"
    )

    orders["sales_amount"] = (
        orders["quantity"] * orders["price"]
    )

    return customers, products, orders


def load_data(customers, products, orders):

    customers.to_csv(
        r"E:\Ecommerce_Project\Data\clean_customers.csv",
        index=False
    )

    products.to_csv(
        r"E:\Ecommerce_Project\Data\clean_products.csv",
        index=False
    )

    orders.to_csv(
        r"E:\Ecommerce_Project\Data\clean_orders.csv",
        index=False
    )

    print("Data successfully loaded.")

def main():

    print("Starting ETL Pipeline...")

    customers, products, orders = extract_data()

    print("Extraction completed.")

    customers, products, orders = transform_data(
        customers,
        products,
        orders
    )

    print("Transformation completed.")

    load_data(
        customers,
        products,
        orders
    )

    print("ETL Pipeline completed successfully.")


if __name__ == "__main__":
    main()
