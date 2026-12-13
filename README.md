# Phase 1: SQL and Data Analytics

Phase 1 focused on SQL, PostgreSQL, data modeling, and e-commerce sales analytics using the Olist dataset.

## What I Learned

- SQL queries, joins, subqueries, CTEs, and window functions
- DDL, DML, constraints, transactions, and ACID properties
- Data normalization, fact and dimension tables, and star/snowflake schemas
- Indexes, query execution plans, and partitioning

## Hands-On Work

- Set up PostgreSQL and pgAdmin
- Imported and explored the Olist e-commerce dataset
- Created database relationship documentation
- Performed customer, product, seller, payment, and revenue analysis

## Mini-Project

- Built an Olist e-commerce sales analytics mini-project using PostgreSQL
- Analyzed customers, products, sellers, payments, orders, and revenue
- Documented relationships across the database tables
- Identified top customers, products, sellers, states, and product categories
- Calculated average order value and customer purchase frequency







## Phase 2: Python for Data Engineering

Phase 2 focused on Python programming and building a weather data pipeline.

### What I Learned

- Python fundamentals, data types, control flow, functions, comprehensions, and exception handling
- Lists, tuples, dictionaries, sets, and Big-O complexity
- NumPy arrays, broadcasting, vectorization, indexing, and numerical operations
- Pandas data manipulation, merging, grouping, pivot tables, and missing-value handling
- File handling for CSV, JSON, and Parquet data
- Classes, objects, inheritance, polymorphism, and object-oriented data pipelines
- REST API requests, logging, virtual environments, and package management

### Hands-On Work

- Created and activated a Python virtual environment
- Used NumPy and Pandas for data processing
- Read and wrote CSV, JSON, and Parquet files
- Fetched hourly Hyderabad weather data from the Open-Meteo REST API and saved it to CSV
- Handled API and timeout errors
- Added file and console logging with Python's `logging` module
- Used SQLite to store and update processed records

### Mini-Project

- Built a weather data pipeline that extracts hourly weather data from the Open-Meteo API
- Converted API JSON data into a Pandas DataFrame
- Cleaned timestamps and weather values
- Loaded 24 records into a SQLite database
- Verified pipeline execution through log files

## Phase 3: Distributed Data Systems and Lakehouse

Phase 3 covers distributed computing, big data storage, processing, and modern
lakehouse architecture.

### What I Learned

- Distributed computing concepts: partitioning, parallelism, shuffling, data locality, skew, and fault tolerance
- HDFS architecture, including blocks, NameNodes, DataNodes, and replication
- The CAP theorem and consistency, availability, and partition tolerance
- Batch, streaming, and micro-batch processing, including windows and event time
- Big data file formats: CSV, JSON, Avro, Parquet, ORC, and text
- Data lakes, data warehouses, and lakehouses, including Delta Lake and Bronze/Silver/Gold layers

### Hands-On Work

- Compared CSV and Parquet file sizes and Pandas read times using hourly weather data
- Converted the weather dataset to Parquet and verified that the data was preserved
- Documented the results and insights from the file-format comparison
- Reviewed lakehouse architecture and summarized its main components

### Mini-Project

- Built a small file-format comparison using the Hyderabad hourly weather dataset
- Converted the weather CSV data to compressed Parquet and checked the converted data
- Measured and compared file sizes and median read times, then documented the findings
- For this small sample, Parquet was larger and slower to read than CSV
- See the [weather CSV](./Phase-02/hands_on_activities/rest_api/weather.csv), [comparison report](./Phase-03/hands_on_activities/file_format_comparison.md), [benchmark script](./Phase-03/hands_on_activities/compare_file_formats.py), and [Parquet output](./Phase-03/hands_on_activities/weather.parquet)
