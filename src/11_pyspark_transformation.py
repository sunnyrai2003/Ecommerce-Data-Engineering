from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum, round


# ---------------------------------------------------------
# 1. CREATE SPARK SESSION
# ---------------------------------------------------------

spark = (
    SparkSession.builder
    .appName("EcommerceDataTransformation")
    .master("local[*]")
    .config(
        "spark.jars.packages",
        "org.postgresql:postgresql:42.7.8"
    )
    .getOrCreate()
)

print("✅ Spark Session started!")


# ---------------------------------------------------------
# 2. POSTGRESQL CONNECTION
# ---------------------------------------------------------

jdbc_url = "jdbc:postgresql://localhost:5432/ecommerce_dw"

properties = {
    "user": "hareshdhasade",
    "password": "",
    "driver": "org.postgresql.Driver"
}


# ---------------------------------------------------------
# 3. READ TABLES FROM POSTGRESQL
# ---------------------------------------------------------

orders = spark.read.jdbc(
    url=jdbc_url,
    table="orders",
    properties=properties
)

customers = spark.read.jdbc(
    url=jdbc_url,
    table="customers",
    properties=properties
)

products = spark.read.jdbc(
    url=jdbc_url,
    table="products",
    properties=properties
)

print("✅ Data loaded from PostgreSQL!")


# ---------------------------------------------------------
# 4. JOIN ORDERS + CUSTOMERS + PRODUCTS
# ---------------------------------------------------------

sales_data = (
    orders
    .join(
        customers,
        orders.customer_id == customers.customer_id,
        "inner"
    )
    .join(
        products,
        orders.product_id == products.product_id,
        "inner"
    )
)


# ---------------------------------------------------------
# 5. SELECT REQUIRED COLUMNS
# ---------------------------------------------------------

sales_data = sales_data.select(
    orders.order_id,
    orders.order_date,
    customers.customer_id,
    customers.name.alias("customer_name"),
    customers.city,
    products.product_id,
    products.product_name,
    products.category,
    orders.quantity,
    products.price,
    orders.sales_amount
)


# ---------------------------------------------------------
# 6. SHOW TRANSFORMED DATA
# ---------------------------------------------------------

print("\n========== TRANSFORMED DATA ==========")

sales_data.show(truncate=False)


# ---------------------------------------------------------
# 7. TOTAL SALES BY CATEGORY
# ---------------------------------------------------------

category_sales = (
    sales_data
    .groupBy("category")
    .agg(
        round(sum("sales_amount"), 2).alias("total_sales")
    )
    .orderBy(col("total_sales").desc())
)

print("\n========== SALES BY CATEGORY ==========")

category_sales.show()


# ---------------------------------------------------------
# 8. TOTAL SALES BY CITY
# ---------------------------------------------------------

city_sales = (
    sales_data
    .groupBy("city")
    .agg(
        round(sum("sales_amount"), 2).alias("total_sales")
    )
    .orderBy(col("total_sales").desc())
)

print("\n========== SALES BY CITY ==========")

city_sales.show()


# ---------------------------------------------------------
# 9. SAVE ANALYTICS DATASET
# ---------------------------------------------------------

sales_data.write.mode("overwrite").parquet(
    "data/pyspark_sales"
)

print("\n✅ PySpark analytics dataset created!")
print("Location: data/pyspark_sales")


# ---------------------------------------------------------
# 10. STOP SPARK
# ---------------------------------------------------------

spark.stop()

print("✅ Spark Session stopped!")
