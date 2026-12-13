# **Practical 1: PostgreSQL Setup and Dataset Loading**

## **1. Objective**

To set up a local PostgreSQL database, download a public e-commerce dataset, and load the dataset into the database for SQL practice.

## **2. PostgreSQL Setup**

- Installed PostgreSQL locally on my system.
- Used **pgAdmin 4** to interact with and manage the database.
- Connected to the local PostgreSQL server.
- Created a database named `sales_analytics`.

```
CREATE DATABASE sales_analytics;
```

## **3. Dataset Download**

- Selected the **Brazilian E-Commerce Public Dataset by Olist** from Kaggle.
- Downloaded the dataset as a ZIP file.
- Extracted the ZIP file to access the CSV files.
- The dataset contains information about customers, orders, products, sellers, payments and reviews.

## **4. Loading Dataset into PostgreSQL**

Since the downloaded dataset was in CSV format, I needed to convert the CSV data into database tables.

I followed these steps:

1. Opened pgAdmin and connected to the `sales_analytics` database.
2. Opened the Query Tool to execute SQL commands.
3. Created tables corresponding to the CSV files.
4. Defined column names and appropriate data types for each table.
5. Opened the table's Import/Export Data option.
6. Selected Import and browsed for the corresponding CSV file.
7. Selected CSV as the format and enabled the Header option because the first row contained column names.
8. Started the import process.
9. Repeated the process for the remaining CSV files.

## **5. Checking Whether Data Was Loaded Correctly**

After importing the files, I used SQL queries to verify the data.

**Check available tables:**

```
SELECT table_name
FROM information_schema.tables
WHERE table_schema = 'public';
```

This displays the tables created in the database.

**Check the number of records:**

```
SELECT COUNT(*) FROM customers;
```

This returns the total number of records imported into the customers table.

**View imported records:**

```
SELECT * FROM customers
LIMIT 10;
```

This displays the first 10 records to check whether the data was imported properly.

**Check missing values:**

```
SELECT COUNT(*)
FROM customers
WHERE customer_id IS NULL;
```

This checks whether customer IDs contain NULL values.

## **6. Final Outcome**

- Set up PostgreSQL locally.
- Created the `sales_analytics` database.
- Downloaded and extracted the Olist dataset.
- Imported CSV files into corresponding database tables.
- Used SQL queries to verify table creation and imported records.
- Prepared the database for further SQL practice and sales analysis.

## **7. Key Learnings**

- PostgreSQL database setup and management.
- Creating databases and tables.
- Importing CSV files into relational databases.
- Understanding how real-world datasets are organized.
- Verifying imported data using SQL queries.