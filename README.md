# E-Commerce Data Engineering Pipeline

## Project Overview

This project is an end-to-end E-Commerce Data Engineering Pipeline.

The pipeline collects e-commerce data from CSV files, performs data
cleaning and validation using Python and Pandas, loads the data into
PostgreSQL, builds a data warehouse using a star schema, performs
transformations using PySpark, and automates the workflow using
Apache Airflow.

The final processed data is connected to Power BI for analytics and
dashboard visualization.

## Project Architecture

CSV Data
   ↓
Python & Pandas
   ↓
Data Cleaning
   ↓
Data Validation
   ↓
PostgreSQL
   ↓
Data Warehouse
   ↓
Apache Airflow
   ↓
PySpark
   ↓
Power BI Dashboard

## Technologies Used

- Python
- Pandas
- NumPy
- PostgreSQL
- SQL
- Apache Airflow
- PySpark
- Power BI
- Git & GitHub

## Key Features

- CSV data ingestion using Python
- Data profiling and quality analysis
- Data cleaning and preprocessing using Pandas
- Data validation with quality checks
- PostgreSQL database integration
- Incremental data loading
- SQL-based data analytics
- Data warehouse implementation using a star schema
- Dimension and fact tables
- PySpark-based data transformation
- Automated ETL workflow using Apache Airflow
- Power BI dashboard for sales analytics
- City, category, product, and daily sales analysis
- Interactive City and Date filters

## Project Structure

```text
ecommerce-data-engineering/
│
├── data/
│   ├── customers.csv
│   ├── products.csv
│   ├── orders.csv
│   ├── clean_customers.csv
│   ├── clean_products.csv
│   ├── clean_orders.csv
│   └── powerbi_sales.csv
│
├── src/
│   ├── 01_ingestion.py
│   ├── 02_data_profiling.py
│   ├── 03_transform.py
│   ├── 04_validation.py
│   ├── 05_data_profiling.py
│   ├── 06_data_cleaning.py
│   ├── 07_data_validation.py
│   ├── 08_load_to_postgres.py
│   ├── 09_incremental_load.py
│   ├── 10_load_warehouse.py
│   ├── 11_pyspark_transformation.py
│   └── etl_pipeline.py
│
├── sql/
│   ├── schema.sql
│   ├── analytics.sql
│   ├── warehouse.sql
│   └── load_warehouse.sql
│
├── notebooks/
├── logs/
├── docs/
├── requirements.txt
└── README.md

## Data Warehouse

The project uses a Star Schema for analytical reporting.

### Dimension Tables

- `dim_customer` — Customer information
- `dim_product` — Product information
- `dim_date` — Date-related information

### Fact Table

- `fact_sales` — Stores sales transactions and measures such as quantity,
  price, and sales amount.

### Star Schema

```text
                 dim_customer
                      |
                      |
dim_product ---- fact_sales ---- dim_date

## ETL Pipeline

The data pipeline follows these main steps:

1. Data Ingestion
2. Data Profiling
3. Data Cleaning
4. Data Validation
5. PostgreSQL Loading
6. Incremental Loading
7. Data Warehouse Loading
8. PySpark Transformation
9. Power BI Reporting

## Apache Airflow

Apache Airflow is used to automate and schedule the data pipeline.

The Airflow DAG executes the following tasks:

- Data Ingestion
- Data Cleaning
- Data Validation
- Load to PostgreSQL
- Load Data Warehouse
- PySpark Transformation

The pipeline is scheduled using an Airflow DAG with a daily schedule.

## PySpark

PySpark is used for distributed data transformation and analytical processing.

The PySpark pipeline:

- Reads data from PostgreSQL
- Joins orders, customers, and products
- Calculates sales analytics
- Generates sales analysis by category
- Generates sales analysis by city
- Stores the transformed dataset in Parquet format

## Power BI Dashboard

The processed e-commerce data is visualized using Power BI.

The dashboard includes:

- Total Sales
- Total Orders
- Total Quantity
- Sales by City
- Sales by Product
- Sales by Category
- Daily Sales Trend

Interactive filters are available for:

- City
- Order Date

## Project Results

The pipeline successfully processed the e-commerce dataset and generated:

- 9 orders
- 14 total quantities sold
- ₹138,000 total sales

The project demonstrates an end-to-end data engineering workflow from
raw data ingestion to data processing, warehousing, automation, and
business intelligence reporting.

## License

This project is created for educational and portfolio purposes.
