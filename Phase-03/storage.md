# **Data Lake vs Data Warehouse vs Data Lakehouse**

These three concepts are fundamental to modern data engineering. To understand Databricks properly, it is important to understand why these architectures exist, what problems each one solves, how data moves through them, how data is stored, and how companies use them together.

We will build the understanding from the ground up.

First, imagine an e-commerce company like Amazon or Flipkart. It generates enormous amounts of data every day:

- Customer details and registrations.
- Orders, payments, refunds, and cancellations.
- Product details, prices, and inventory.
- Website clicks, searches, and browsing history.
- Application logs and server events.
- Images, videos, and customer reviews.
- Data from delivery partners and external APIs.

The company wants to use this data for different purposes:

- Generate daily sales reports.
- Understand customer purchasing behaviour.
- Track product demand.
- Detect fraudulent transactions.
- Train machine learning models.
- Build recommendation systems.
- Monitor its application in real time.

The challenge is that these different types of data have different structures and processing requirements. Storing everything in one traditional database is often impractical.

This is where data lakes, data warehouses, and lakehouses come into the picture.

## **1. First understand the difference between operational and analytical systems**

Before understanding the three architectures, we need to distinguish two types of workloads.

### **Operational systems – OLTP**

OLTP stands for Online Transaction Processing.

These systems handle the day-to-day activities of a business.

For example, when you purchase a mobile phone from an e-commerce website:

1. The application receives your order.
2. The system checks product availability.
3. It records the order.
4. It processes the payment.
5. It updates inventory.
6. It generates an order confirmation.

These operations happen continuously, and the system must respond quickly.

Typical characteristics:

- Frequent inserts, updates, and deletes.
- Many small transactions.
- Fast response times.
- Strong consistency requirements.
- Usually deal with individual records or small groups of records.

Examples include PostgreSQL, MySQL, SQL Server, and transactional application databases.

### **Analytical systems – OLAP**

OLAP stands for Online Analytical Processing.

These systems are designed to understand business data and identify patterns.

For example, a company may ask:

- What were our total sales during the previous year?
- Which products generated the highest revenue?
- Which customers purchased more than five times?
- Which cities have the highest cancellation rates?
- How did monthly revenue change compared with the previous month?

These queries may process millions or billions of records.

Typical characteristics:

- Large read operations.
- Complex queries and aggregations.
- Historical data analysis.
- Data from multiple sources.
- Reporting, dashboards, and machine learning.

Examples include Snowflake, Google BigQuery, Amazon Redshift, and Databricks SQL.

**Why this distinction matters:** Operational databases are designed to run business transactions. Analytical platforms are designed to analyse large amounts of business data. Data lakes, warehouses, and lakehouses are architectures for organizing and serving analytical data.

# **2. Data Warehouse**



A **Data Warehouse (DWH)** is a centralized system that collects data from multiple sources, transforms it into a consistent and structured form, and stores it for reporting and analysis.

The main purpose is to provide reliable, organized data for business decisions.

Let's understand how it works using our e-commerce company.

### **2.1 Why do we need a data warehouse?**

Imagine the company has separate databases:

| Source system      | Information stored   |
| ------------------ | -------------------- |
| Customer database  | Customer details     |
| Order database     | Order information    |
| Payment database   | Payment transactions |
| Inventory database | Stock information    |
| Delivery database  | Shipment information |

Now the management wants to know:

"How much revenue did we generate from customers in Hyderabad during November?"

The required information exists in multiple systems.

The customer database knows the customer's location. The order database knows the orders. The payment database knows the payment amounts.

If every report directly queries all operational databases, it can create several problems:

- It increases the workload on production databases.
- Different systems may represent the same information differently.
- Data may arrive at different times.
- Business calculations may be inconsistent.
- Complex reporting queries can become difficult to maintain.

A data warehouse solves this by bringing the required information into a centralized analytical environment.

### **2.2 How a data warehouse works**

A typical data warehouse pipeline looks like this:

**1. Data Sources**

PostgreSQL · MySQL · APIs · CRM · ERP · Files

**2. Data Extraction**

Collect data from different source systems

**3. Staging Area**

Temporarily hold extracted data before processing

**4. Transformation and Cleaning**

Clean · Validate · Join · Standardize · Deduplicate

**5. Data Warehouse**

Structured, integrated, historical data

**6. Data Consumption**

SQL · Power BI · Tableau · Reports · Analytics

Let's understand each stage.

**Stage 1: Data sources**

Data comes from different systems.

For example:

- PostgreSQL stores orders.
- MySQL stores customer details.
- A payment API provides transaction information.
- A CSV file contains monthly product targets.

These systems have different schemas and data types.

**Stage 2: Extraction**

Data is extracted from the source systems.

Extraction can happen in two common ways:

- Full extraction: Copy all the required data.
- Incremental extraction: Copy only new or changed records.

For example, instead of extracting all 10 million orders every day, the pipeline can extract only the orders created or modified since the previous run.

This reduces unnecessary data transfer and processing.

**Stage 3: Staging area**

A staging area is an intermediate location where extracted data is temporarily stored before it enters the warehouse.

Why is this needed?

Suppose you extract data from five different systems. You don't necessarily want to immediately insert everything into final analytical tables.

You may first need to:

- Check whether extraction completed successfully.
- Validate incoming records.
- Handle duplicates.
- Compare record counts.
- Handle incomplete or malformed data.

Staging provides a controlled area for these operations.

It may be implemented using database tables, temporary storage, or files.

**Stage 4: Transformation**

This is where raw source data becomes suitable for business analysis.

Suppose the payment system stores:

```
500
800
300
```

But the company wants consistent currency values, transaction status, customer information, and order details.

Transformations may include:

- Removing duplicate records.
- Handling missing values.
- Standardizing date formats.
- Converting currencies.
- Joining customer, order, and payment data.
- Applying business rules.
- Calculating revenue and other metrics.

For example, the business may define revenue as successful payments minus refunds. The transformation logic implements that definition consistently.

**Stage 5: Data warehouse storage**

The transformed data is stored in structured tables.

For example:

```
customers
----------
customer_id
customer_name
city
registration_date

orders
----------
order_id
customer_id
order_date
order_status

payments
----------
payment_id
order_id
payment_amount
payment_status
```

The warehouse now contains integrated data that can be queried without repeatedly accessing every operational system.

**Stage 6: Data consumption**

Business users, analysts, and applications access the warehouse.

For example:

```
SELECT
    c.city,
    SUM(p.payment_amount) AS total_revenue
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
JOIN payments p
    ON o.order_id = p.order_id
WHERE p.payment_status = 'SUCCESS'
GROUP BY c.city;
```

A dashboard can display revenue by city, month, or product category.

This is the end-to-end purpose of a data warehouse.

### **2.3 How data is organized inside a data warehouse**

A warehouse does not simply store all data randomly. It organizes data into structures that make analytical queries easier.

Two important concepts are **fact tables** and **dimension tables**.

#### **Fact tables**

A fact table stores measurable business events.

For an e-commerce company, an order or payment is a business event.

Example: `fact_orders`

| order_id | customer_key | product_key | date_key | quantity | sales_amount |
| -------- | ------------ | ----------- | -------- | -------- | ------------ |
| 101      | 1            | 10          | 20261201 | 2        | 1000         |
| 102      | 2            | 11          | 20261201 | 1        | 800          |
| 103      | 1            | 12          | 20261202 | 3        | 900          |

It contains numerical values that businesses want to analyse, such as:

- Sales amount.
- Quantity.
- Discount.
- Profit.
- Tax.
- Payment amount.

It also contains keys that connect the facts to descriptive information.

#### **Dimension tables**

Dimension tables provide context about the facts.

For example, `dim_customer`:

| customer_key | customer_id | customer_name | city      |
| ------------ | ----------- | ------------- | --------- |
| 1            | C01         | Rahul         | Hyderabad |
| 2            | C02         | Priya         | Bengaluru |

`dim_product`:

| product_key | product_id | product_name | category    |
| ----------- | ---------- | ------------ | ----------- |
| 10          | P01        | Laptop       | Electronics |
| 11          | P02        | Mouse        | Accessories |
| 12          | P03        | Keyboard     | Accessories |

`dim_date`:

| date_key | date       | month    | year |
| -------- | ---------- | -------- | ---- |
| 20261201 | 2026-12-01 | December | 2026 |
| 20261202 | 2026-12-02 | December | 2026 |

The fact table contains measurements, and the dimension tables describe those measurements.

Now the company can answer:

- What is the total sales amount for each city?
- Which product category generates the highest revenue?
- What is the monthly sales trend?
- Which customers purchase most frequently?

#### **Star schema**

A star schema is a common data warehouse design.

A central fact table connects to multiple dimension tables.

For example:

```
                dim_customer
                      |
                      |
dim_product ---- fact_orders ---- dim_date
                      |
                      |
                 dim_store
```

It is called a star schema because the structure resembles a star.

The fact table is in the centre, and dimension tables surround it.

#### **Snowflake schema**

A snowflake schema takes normalization further by dividing dimension information into related tables.

For example:

```
fact_orders
     |
dim_customer
     |
dim_city
     |
dim_state
     |
dim_country
```

Instead of keeping all geographical information in one customer dimension, it separates city, state, and country into additional tables.

This reduces repeated descriptive information but can require more joins.

**The practical difference:** Star schemas are generally simpler for analytical queries. Snowflake schemas provide more normalized dimensions but can make queries more complex.

### **2.4 ETL and ELT in a data warehouse**

These terms describe when transformation happens relative to loading data into the target system.

**ETL – Extract, Transform, Load**

```
Source → Extract → Transform → Load into Warehouse
```

Example:

1. Extract orders from PostgreSQL.
2. Clean and standardize them using Python or Spark.
3. Load the transformed records into warehouse tables.

The data is transformed before it enters the final warehouse.

**ELT – Extract, Load, Transform**

```
Source → Extract → Load into Warehouse → Transform
```

Example:

1. Extract raw order data.
2. Load it into the warehouse.
3. Use SQL inside the warehouse to clean, join, and aggregate it.

Modern cloud warehouses often support ELT because they have substantial processing power and can execute transformations directly where the data is stored.

### **2.5 Schema-on-write**

This is a very important data warehouse concept.

A schema defines the structure of a dataset: column names, data types, and relationships.

In a traditional warehouse, data is generally expected to follow a defined structure before it is loaded into the final tables.

For example, suppose the warehouse expects:

```
order_id       INTEGER
customer_id    STRING
amount         DECIMAL
order_date     DATE
```

But the source sends:

```
order_id       "101"
customer_id    "C01"
amount         "500 rupees"
order_date     "01-Dec-2026"
```

The incoming values need to be validated and converted into the expected types.

If the data cannot be converted, the pipeline must handle it through rejection, correction, or a designated error-handling process.

This is called **schema-on-write** because the data structure is enforced as the data is written into the warehouse.

### **2.6 Data marts**

A data mart is a smaller, subject-oriented section of a data warehouse designed for a particular business department or purpose.

For example:

| Data mart      | Main users      | Purpose                        |
| -------------- | --------------- | ------------------------------ |
| Sales mart     | Sales team      | Revenue and order analysis     |
| Finance mart   | Finance team    | Payments, expenses, profit     |
| Marketing mart | Marketing team  | Campaign and customer analysis |
| Inventory mart | Operations team | Stock and product movement     |

The company may have one central warehouse but multiple data marts.

A sales analyst does not necessarily need access to every finance or employee dataset.

Data marts can also simplify data access and improve governance.

### **2.7 Historical data and slowly changing dimensions**

A warehouse is particularly useful for historical analysis.

Consider a customer whose city changes.

Initially:

```
customer_id = C01
city = Hyderabad
```

Later:

```
customer_id = C01
city = Bengaluru
```

Should the warehouse simply overwrite Hyderabad with Bengaluru?

It depends on the business requirement.

If the company wants to know the customer's current city only, it may overwrite the old value.

But if it wants to know where the customer lived when an earlier order was placed, it needs to preserve historical information.

This is where Slowly Changing Dimensions (SCD) are used.

- **SCD Type 1:** Overwrite the old value. Previous values are not preserved.
- **SCD Type 2:** Create a new version of the record and preserve the old one.
- **SCD Type 3:** Preserve limited previous information in additional columns.

For Type 2, the customer might look like this:

| customer_id | city      | valid_from | valid_to | current |
| ----------- | --------- | ---------- | -------- | ------- |
| C01         | Hyderabad | Jan 2025   | Jun 2026 | No      |
| C01         | Bengaluru | Jul 2026   | NULL     | Yes     |

This lets the company reconstruct historical customer information.

### **2.8 Advantages and limitations of a data warehouse**

**Advantages**

- Highly organized and structured data.
- Consistent business definitions.
- Efficient analytical queries.
- Strong integration of data from different sources.
- Suitable for reporting, dashboards, and business intelligence.
- Good support for historical analysis and access controls.

**Limitations**

- Data preparation and modelling can take significant time.
- Changes to source schemas may require pipeline and warehouse modifications.
- Traditional warehouse systems are often expensive at very large scale.
- Semi-structured and unstructured data may need substantial preparation.
- Loading and transformation pipelines introduce latency.

A warehouse is excellent when the business knows what data it needs to analyse and wants reliable, structured information.

# **3. Data Lake**

A **Data Lake** is a centralized storage architecture that can hold enormous amounts of raw and processed data in its original format.

Unlike a traditional warehouse, a data lake does not require all incoming data to be transformed into a fixed relational structure before it is stored.

It can store:

- Structured data: CSV, relational exports, Parquet.
- Semi-structured data: JSON, XML, Avro.
- Unstructured data: images, videos, audio, PDFs, text documents.
- Application logs and event streams.
- Machine learning datasets.

The central idea is to store data first and decide how to structure or process it when needed.

### **3.1 Why was the data lake introduced?**

Imagine the same e-commerce company.

It collects millions of orders, customer clicks, product images, application logs, and customer reviews.

A traditional warehouse is mainly designed for structured analytical data.

But the company also wants to:

- Train a recommendation model using customer browsing behaviour.
- Analyse customer reviews using natural language processing.
- Process images using computer vision.
- Investigate application failures using raw logs.
- Store historical clickstream events for future analysis.

It is difficult and expensive to force every type of data into traditional warehouse tables.

The company therefore needs a storage environment that can accept data in many different formats.

That is the data lake.

### **3.2 Where is data stored in a data lake?**

A data lake commonly uses object storage.

Examples:

- Amazon S3.
- Azure Data Lake Storage Gen2.
- Google Cloud Storage.

Object storage is different from a traditional relational database.

It stores data as objects inside buckets or containers, rather than organizing every record as a row in a database table.

For example, an e-commerce company might have:

```
ecommerce-data-lake/
│
├── customers/
│   ├── customers_2026_12.csv
│   └── customer_profiles.json
│
├── orders/
│   ├── orders_2026_12_01.parquet
│   └── orders_2026_12_02.parquet
│
├── payments/
│   └── payments_2026_12.avro
│
├── website-logs/
│   ├── logs_2026_12_01.json
│   └── logs_2026_12_02.json
│
├── product-images/
│   ├── image_001.jpg
│   └── image_002.jpg
│
└── customer-reviews/
    └── reviews.txt
```

These files do not need to have the same format or schema.

The lake can store them in their original form.

### **3.3 How a data lake works**

A common data lake pipeline looks like this:

**1. Multiple Data Sources**

Databases · APIs · Logs · Files · Events · Images

**2. Data Ingestion**

Batch ingestion · Streaming ingestion · CDC

**3. Raw Data Storage**

Original data preserved in object storage

**4. Data Processing**

Clean · Validate · Transform · Enrich · Aggregate

**5. Processed Data Storage**

Parquet and other analytical datasets

**6. Data Consumption**

Spark · SQL engines · Machine learning · BI

Let's go through the important parts.

### **3.4 Data ingestion into a lake**

Ingestion means bringing data from external systems into the lake.

There are three important ways to do it.

**Batch ingestion**

Data is collected periodically.

For example, a company copies all orders created during the previous hour into its data lake.

```
Source database
      |
      | Every hour
      v
Data ingestion pipeline
      |
      v
Object storage
```

Batch ingestion is useful when immediate processing is not required.

**Streaming ingestion**

Data arrives continuously.

For example, customers generate website-click events every second.

A streaming system can continuously collect these events and deliver them into the lake.

Technologies such as Apache Kafka and cloud messaging services are often used for this purpose.

**Change Data Capture (CDC)**

CDC captures changes made inside a source database.

Suppose an order changes from:

```
order_id = 101
status = PLACED
```

to:

```
order_id = 101
status = SHIPPED
```

CDC captures that change rather than repeatedly extracting the entire orders table.

It can capture:

- Inserts.
- Updates.
- Deletes.

This is particularly useful when keeping analytical systems synchronized with operational databases.

### **3.5 Raw data and why we preserve it**

One important data lake practice is retaining the original incoming data.

Suppose the source sends this JSON:

```
{
  "order_id": 101,
  "amount": "500",
  "currency": "INR"
}
```

The pipeline may later discover that the `amount` field should have been numeric rather than a string.

If the original data is preserved, the company can correct the transformation and process the data again.

Without the original data, it may need to retrieve the same information from the source system, which may be difficult or impossible.

Preserving raw data also helps with:

- Auditing.
- Debugging.
- Reprocessing.
- Rebuilding downstream datasets.
- Investigating data quality issues.

This is one reason data lakes are useful as long-term storage environments.

### **3.6 Schema-on-read**

This is the opposite of the traditional warehouse's schema-on-write approach.

In a data lake, data can be stored before a fixed analytical schema is applied.

The structure is interpreted when a consumer reads or processes the data.

For example, a JSON file might contain:

```
{
  "order_id": 101,
  "amount": "500"
}
```

Another file might contain:

```
{
  "order_id": 102,
  "amount": 800,
  "discount": 50
}
```

A processing engine can read these files and apply rules to handle the differences.

The data does not have to be converted into one fixed warehouse schema before being stored.

**Important:** Schema-on-read does not mean that data has no structure or validation. It means the structure can be applied or interpreted at read time rather than being strictly enforced before raw storage.

### **3.7 The Bronze, Silver, and Gold architecture**

This is one of the most important concepts for understanding Databricks.

Many data lake and lakehouse projects organize data into three logical layers called the Medallion Architecture.

**Bronze – Raw layer**

Raw

Original ingested data, with minimal changes.

Example: Raw JSON order events from an API.

**Silver – Cleaned layer**

Validated

Cleaned, standardized, deduplicated, and validated data.

Example: Orders with correct data types, valid dates, and duplicate records removed.

**Gold – Business layer**

Analytics-ready

Business-level aggregations and datasets designed for consumption.

Example: Monthly revenue by city, product, and customer segment.

Let's understand why these layers are separated.

**Bronze layer**

Bronze contains the incoming data as close to its original form as practical.

For example:

```
bronze_orders
-------------
order_id
customer_id
amount
order_timestamp
source_file
ingestion_timestamp
```

It may contain duplicates, missing fields, inconsistent values, or records that need validation.

That is expected at this stage.

The purpose is to retain the incoming data and its ingestion history.

**Silver layer**

Silver contains data that has been cleaned and standardized.

For example:

- Convert amount from string to decimal.
- Convert timestamps into a standard format.
- Remove duplicate orders.
- Handle invalid records.
- Validate customer identifiers.
- Standardize payment status.
- Apply required business rules.

Example:

```
silver_orders
-------------
order_id
customer_id
amount
order_timestamp
payment_status
```

Silver is generally the trusted, reusable data layer for downstream processing.

**Gold layer**

Gold contains data designed for business consumption.

For example:

```
gold_monthly_sales
------------------
month
city
total_orders
total_revenue
average_order_value
```

Power BI or Tableau can use this table directly for dashboards.

Data scientists may also consume Gold datasets for particular machine learning tasks.

**Why not directly build reports from Bronze?**

Because raw data may contain duplicates, incorrect values, inconsistent formats, and incomplete records.

If every dashboard independently handles those problems, the business can end up with different revenue calculations in different reports.

The Silver and Gold layers create reusable, consistent datasets.

### **3.8 The data lake problem: Data Swamp**

A data lake can become difficult to manage if data is stored without proper organization or governance.

Imagine a company has 50,000 files with names like:

```
data1.csv
final_data.csv
new_final_data.csv
orders_latest.csv
orders_latest_updated.csv
```

Nobody knows:

- Which files are correct.
- Who owns the data.
- Whether the data is current.
- What each column means.
- Whether the data contains sensitive information.
- Which version should be used.

This is called a **Data Swamp**: a poorly managed data lake in which data becomes difficult to discover, trust, and use.

A well-managed data lake therefore needs:

- Metadata management.
- Cataloguing and discovery.
- Data quality checks.
- Access controls.
- Naming conventions.
- Data lineage.
- Retention and deletion policies.
- Monitoring and ownership.

A lake is not automatically reliable just because it stores large amounts of data.

### **3.9 Advantages and limitations of a data lake**

**Advantages**

- Stores structured, semi-structured, and unstructured data.
- Can retain original source data.
- Scales to very large storage volumes.
- Supports machine learning and advanced analytics.
- Uses relatively inexpensive object storage.
- Allows different processing engines to access the same storage.

**Limitations**

- Raw data may be difficult to query directly.
- Data quality can become inconsistent.
- Governance and security require careful management.
- File-based storage alone does not guarantee reliable transactions.
- Concurrent reads and writes can become complicated.
- Small files and poor partitioning can hurt performance.

That last group of limitations is important. It leads directly to the development of the data lakehouse.

# **4. Data Lakehouse**

A **Data Lakehouse** combines the flexibility and scalable storage of a data lake with important data management and analytical capabilities traditionally associated with data warehouses.

The idea is to use a common data storage foundation for multiple workloads, while adding mechanisms that make the data reliable, manageable, and queryable.

To understand why it was introduced, we need to understand a major problem with traditional data lakes.

### **4.1 What problems existed in traditional data lakes?**

Consider an e-commerce company storing its orders as Parquet files in object storage.

Initially, the company has:

```
orders/
    orders_001.parquet
    orders_002.parquet
    orders_003.parquet
```

The company uses Apache Spark to process these files.

Now imagine two different processes operating on the same dataset.

- Process A is inserting 10,000 new orders.
- Process B is reading orders to generate a dashboard.

Several problems can occur if the storage layer only consists of ordinary files.

**Problem 1: No reliable multi-file transaction**

Suppose Process A needs to write five new Parquet files.

It successfully writes three files but crashes before writing the remaining two.

Now the storage location contains only part of the intended update.

A reader may encounter an incomplete dataset.

The problem is that ordinary object storage does not automatically provide a transaction covering an entire group of files.

**Problem 2: Concurrent operations**

Suppose two processes update the same dataset simultaneously.

- Process A is updating order records.
- Process B is deleting cancelled orders.

Without a coordination mechanism, their operations can interfere with each other.

**Problem 3: Updating and deleting records**

Parquet is designed primarily for analytical storage.

It is not a transactional database where an individual record can simply be updated in place.

For example, if an order changes from `PLACED` to `SHIPPED`, the system needs a way to represent that change reliably.

**Problem 4: Schema changes**

Suppose a dataset initially contains:

```
order_id
customer_id
amount
```

Later, the company introduces:

```
delivery_status
```

Different files might now have different schemas.

Without proper schema management, queries can become inconsistent or fail.

**Problem 5: Historical versions**

Suppose someone accidentally overwrites the order dataset.

How can the company return to the previous correct version?

Ordinary Parquet files do not inherently provide a complete table-level version history.

These limitations made it difficult to use a traditional file-based data lake as the foundation for reliable, concurrent analytical workloads.

### **4.2 What does a lakehouse add?**

A lakehouse adds a **table format and transaction management layer** on top of data lake storage.

This is a crucial distinction.

The underlying files can still be Parquet files stored in object storage.

But a transaction layer maintains information about which files belong to the table, which versions are valid, and how changes should become visible to readers.

Conceptually:

**Data consumers and processing engines**

Spark · SQL · BI · Machine Learning · Streaming

**Lakehouse table format and transaction layer**

ACID transactions · Schema enforcement · Version history · Metadata

**Cloud object storage**

Parquet data files · Transaction log · Metadata files

The lakehouse does not necessarily replace the underlying storage. It improves how data stored there is organized, managed, and accessed.

### **4.3 What is Delta Lake?**

This is where Databricks becomes particularly relevant.

**Delta Lake** is an open-source storage framework that adds a transactional layer to data lakes. It is closely associated with Databricks and is widely used to build lakehouse architectures.

Delta Lake commonly stores table data as Parquet files and maintains a transaction log in the table's storage directory.

For example:

```
orders_delta/
│
├── part-00001.parquet
├── part-00002.parquet
├── part-00003.parquet
│
└── _delta_log/
    ├── 00000000000000000000.json
    ├── 00000000000000000001.json
    ├── 00000000000000000002.json
    └── ...
```

Let's understand what each part does.

**Parquet files**

These contain the actual table data.

They store the rows and columns of the orders dataset in an efficient columnar format.

`_delta_log`**&#x20;directory**

This contains the transaction history and metadata needed to understand the state of the Delta table.

It records information about operations such as:

- Adding data files.
- Removing data files from the current table version.
- Changing table metadata.
- Updating the schema.
- Recording transaction information.

The log allows Delta Lake to determine which data files are part of a particular table version.

This is the foundation of its transactional behaviour.

### **4.4 How ACID transactions work in a lakehouse**

ACID stands for:

- Atomicity.
- Consistency.
- Isolation.
- Durability.

These are important properties of reliable database transactions.

Let's understand them in the context of Delta Lake.

**A – Atomicity**

An operation should either complete successfully or not become visible as a partial operation.

Suppose a process is inserting 10,000 orders.

It writes the required Parquet files, but fails before committing the transaction.

Those files may physically exist in storage, but they are not part of the committed table version.

The transaction log determines which files are officially part of the table.

Therefore, readers do not treat an incomplete write as a successfully committed table update.

**C – Consistency**

A successful transaction must leave the table in a valid state according to its applicable rules.

For example, if the table requires `order_id` to be an integer, a write containing incompatible data should be rejected when schema enforcement applies.

**I – Isolation**

Concurrent operations should not expose incomplete or inconsistent intermediate results.

Suppose:

- Process A inserts new orders.
- Process B reads the table.

Process B can read a consistent committed version while Process A is working.

Once Process A commits, a subsequent read can see the new version.

Delta Lake uses optimistic concurrency control to coordinate conflicting operations.

It generally allows operations to proceed and checks for conflicts when they attempt to commit.

**D – Durability**

Once a transaction is successfully committed, the committed change is recorded in the transaction history and survives normal application failures.

The underlying cloud storage provides the persistent storage.

These properties make a lakehouse table more reliable than treating a collection of Parquet files as an unmanaged dataset.

### **4.5 Understand a Delta transaction step by step**

Suppose a Delta table currently has version 0:

```
Version 0:
orders_001.parquet
orders_002.parquet
```

The table contains 1,000 orders.

Now a pipeline wants to insert another 500 orders.

The process works conceptually like this:

1. Spark reads the existing table metadata.
2. It processes the incoming 500 orders.
3. It writes new Parquet files to storage.
4. Delta Lake prepares a transaction describing the changes.
5. It checks whether the transaction can safely commit against the current table version.
6. If successful, it commits a new transaction log version.
7. Readers can now see the new committed table version.

The result:

```
Version 0:
orders_001.parquet
orders_002.parquet

Version 1:
orders_001.parquet
orders_002.parquet
orders_003.parquet
```

The new transaction log version records the addition of the new file.

The important point is that the table is not defined simply by every Parquet file sitting inside a directory.

It is defined by the files registered as active in its transaction log.

### **4.6 How UPDATE, DELETE, and UPSERT work**

Traditional Parquet files are not designed for individual in-place record updates.

Delta Lake provides operations that make table modifications possible.

Let's say the order table contains:

| order_id | status    | amount |
| -------- | --------- | ------ |
| 101      | PLACED    | 500    |
| 102      | PLACED    | 800    |
| 103      | CANCELLED | 300    |

Now order 101 has been shipped.

**UPDATE**

```
UPDATE orders
SET status = 'SHIPPED'
WHERE order_id = 101;
```

Delta Lake records the table change through a new transaction.

It does not normally modify the existing Parquet row directly. It writes replacement data as necessary and updates the transaction log to describe the new table state.

**DELETE**

```
DELETE FROM orders
WHERE status = 'CANCELLED';
```

The cancelled record is removed from the current logical table state.

The old data may still physically exist until storage cleanup is performed.

**UPSERT / MERGE**

UPSERT means inserting a new record or updating an existing one, depending on whether a matching record already exists.

Suppose a CDC pipeline sends this update:

```
order_id = 101
status = SHIPPED
```

The company wants to update order 101 if it exists, otherwise insert it.

A Delta `MERGE` can implement this:

```
MERGE INTO orders AS target
USING incoming_orders AS source
ON target.order_id = source.order_id

WHEN MATCHED THEN
    UPDATE SET target.status = source.status

WHEN NOT MATCHED THEN
    INSERT (order_id, status, amount)
    VALUES (
        source.order_id,
        source.status,
        source.amount
    );
```

This is particularly useful for incremental data pipelines and CDC.

### **4.7 Schema enforcement and schema evolution in Delta Lake**

We discussed schema evolution in the file formats section. In a lakehouse, it becomes an important table-management feature.

**Schema enforcement**

Suppose the Delta table has this schema:

```
order_id: INTEGER
amount: DECIMAL
```

Now an incoming DataFrame has:

```
order_id: STRING
amount: STRING
```

If the incoming data is incompatible with the target schema, Delta Lake can reject the write rather than silently accepting an incompatible table structure.

This protects data quality.

**Schema evolution**

Now suppose the business adds a new field:

```
delivery_status: STRING
```

The table can be updated to accommodate the new column using supported schema evolution options.

For example, Spark writes can use `mergeSchema` when the intended operation is to add compatible fields.

Schema evolution must be managed carefully. Automatically accepting every unexpected schema change can create problems for downstream consumers.

### **4.8 Time travel – going back to previous table versions**

This is one of the most useful Delta Lake capabilities.

Suppose:

```
Version 0 → 1,000 orders
Version 1 → 1,500 orders
Version 2 → 1,800 orders
Version 3 → Incorrect data was inserted
```

You discover that version 3 contains incorrect records.

With Delta Lake time travel, you can query a previous version:

```
SELECT *
FROM orders VERSION AS OF 2;
```

You can also query using a supported timestamp:

```
SELECT *
FROM orders TIMESTAMP AS OF '2026-12-12 10:00:00';
```

This lets you inspect an earlier committed table state.

You can also restore a table to a previous version using Delta Lake's `RESTORE` operation.

Time travel is useful for:

- Recovering from accidental updates.
- Comparing historical table versions.
- Debugging data pipeline problems.
- Auditing changes.
- Reproducing previous analytical results.

There is an important limitation: time travel depends on retaining the necessary transaction-log history and data files. If old files are removed through `VACUUM`, older versions that depend on them may no longer be available.

### **4.9 Why Delta Lake still uses Parquet**

This is a very important distinction.

Delta Lake and Parquet are not competitors.

They operate at different levels.

| Parquet                           | Delta Lake                          |
| --------------------------------- | ----------------------------------- |
| File format                       | Table storage framework             |
| Stores columnar data              | Manages table data and transactions |
| Supports compression and encoding | Adds ACID transactions              |
| Has schema metadata               | Adds table-level schema management  |
| No built-in table transaction log | Maintains a transaction log         |
| No native table version history   | Supports time travel                |

Think of it this way:

- Parquet is how the data is physically stored.
- Delta Lake manages how those data files form a reliable, versioned table.

A Delta table commonly consists of Parquet files plus its transaction log.

### **4.10 Advantages and limitations of a lakehouse**

**Advantages**

- Combines scalable object storage with table-level management.
- Supports ACID transactions.
- Supports schema enforcement and evolution.
- Enables updates, deletes, and merges.
- Supports time travel.
- Can serve SQL, analytics, streaming, and machine learning workloads.
- Reduces the need to maintain separate storage systems for every analytical workload.

**Limitations**

- Requires additional metadata and transaction management.
- Performance still depends on file sizes, partitioning, query patterns, and compute resources.
- Small files can cause performance problems.
- Schema changes still need to be planned.
- Time travel is limited by data retention and cleanup.
- A lakehouse does not automatically solve poor data quality or poor governance.

# **5. Understanding the differences between all three**

Now that we understand each architecture, let's compare them from an engineering perspective.

### **5.1 Fundamental architectural difference**

| Area                | Data Warehouse                | Data Lake                                 | Data Lakehouse                                          |
| ------------------- | ----------------------------- | ----------------------------------------- | ------------------------------------------------------- |
| Main purpose        | Business analytics            | Store diverse data                        | Storage plus reliable analytical tables                 |
| Data types          | Primarily structured          | Structured, semi-structured, unstructured | Supports diverse data, with managed analytical tables   |
| Storage             | Warehouse-managed storage     | Object storage is common                  | Object storage with table formats                       |
| Data structure      | Strongly defined tables       | Raw files and datasets                    | Managed tables and files                                |
| Schema approach     | Usually schema-on-write       | Commonly schema-on-read                   | Schema enforcement and evolution at table level         |
| Transactions        | Supported by warehouse engine | Not guaranteed by ordinary files          | Supported by table formats such as Delta Lake           |
| Updates and deletes | Native table operations       | Difficult with unmanaged files            | Managed through table operations                        |
| Historical versions | Depends on warehouse          | Must be implemented separately            | Table versioning and time travel with supported formats |
| Main consumers      | BI and SQL analysts           | Data engineers and data scientists        | BI, data engineering, streaming and ML                  |
| Examples            | Snowflake, BigQuery, Redshift | S3, ADLS, GCS with files                  | Databricks Delta Lake, Apache Iceberg-based platforms   |

### **5.2 How they differ in schema handling**

This is worth remembering:

**Data Warehouse**

Data is generally structured and validated before being written into final analytical tables.

Schema-on-write

**Data Lake**

Data can be stored in its original form and interpreted when it is read or processed.

Schema-on-read

**Data Lakehouse**

Raw data can still be retained, while managed tables provide schema enforcement and controlled schema evolution.

Flexible storage + managed schemas

### **5.3 How they differ in cost and scalability**

A traditional data warehouse may provide highly optimized analytical performance, but its storage and compute costs can be significant depending on the platform and usage.

A data lake commonly uses relatively inexpensive object storage. It can store huge amounts of data without requiring every file to be loaded into a warehouse.

A lakehouse also uses object storage for its data files, while adding a table management layer.

However, don't assume a lakehouse is always cheaper than a warehouse. The total cost depends on compute usage, storage, query patterns, data management, and the cloud provider.

### **5.4 Can a company use all three together?**

Yes. In fact, many organizations have used a data lake and data warehouse together, and some are moving toward lakehouse architectures.

Imagine our e-commerce company.

It receives data from:

- PostgreSQL order database.
- Payment APIs.
- Website clickstream events.
- Product images.
- Customer reviews.

A possible architecture:

```
                  DATA SOURCES
                       |
          +------------+------------+
          |            |            |
       Database       APIs        Events
          |            |            |
          +------------+------------+
                       |
                 DATA INGESTION
                       |
                       v
                   DATA LAKE
                Original/raw data
                       |
                       v
                DATA PROCESSING
                       |
             +---------+---------+
             |                   |
             v                   v
       DATA LAKEHOUSE       DATA WAREHOUSE
       Managed tables       Structured tables
             |                   |
             +---------+---------+
                       |
                       v
               BUSINESS ANALYTICS
                       |
                 BI DASHBOARDS
```

This is an illustrative architecture, not a requirement that every company must use all three.

A company might use a lakehouse as its main analytical storage platform, while still retaining an existing warehouse for specific workloads.

# **6. How Databricks fits into the lakehouse architecture**

Now let's connect everything to Databricks.

Databricks is a data and AI platform built around the lakehouse approach.

It provides tools for ingesting, storing, transforming, querying, governing, and analysing data.

The important thing to understand is that **Databricks is not simply a database or a file storage system.** It is a platform that brings multiple data engineering and analytics capabilities together.

Let's break down its important components.

### **6.1 Cloud object storage – where the actual data lives**

Databricks commonly works with cloud storage such as:

- Azure Data Lake Storage (ADLS).
- Amazon S3.
- Google Cloud Storage.

Suppose a company uses Azure.

Its actual data may be stored in ADLS:

```
Azure Data Lake Storage
│
├── bronze/
│   ├── orders/
│   ├── customers/
│   └── payments/
│
├── silver/
│   ├── orders/
│   ├── customers/
│   └── payments/
│
└── gold/
    ├── sales_summary/
    ├── customer_summary/
    └── product_performance/
```

Databricks uses compute resources to process and query this data.

This distinction is important:

- Storage holds the data.
- Compute processes the data.
- Databricks coordinates the processing and provides the platform for working with it.

In cloud architectures, storage and compute can be scaled independently.

For example, a company can store 100 TB of data without keeping a large processing cluster running continuously.

It can start compute resources when processing is required and stop them afterward.

### **6.2 Apache Spark – the processing engine**

Apache Spark is a distributed data processing engine.

It allows data engineers to process large datasets across multiple machines.

Suppose you have 500 GB of order data.

A single computer may struggle to process it efficiently.

Spark can divide the data into partitions and distribute processing across multiple worker machines.

Databricks provides an environment for running Spark workloads using:

- Python (PySpark).
- SQL.
- Scala.
- Other supported interfaces.

For example:

```
orders = spark.read.format("delta").load(    "/mnt/data/silver/orders")orders.createOrReplaceTempView("orders")result = spark.sql("""    SELECT        payment_status,        SUM(amount) AS total_amount    FROM orders    GROUP BY payment_status""")result.show()
```

This reads a Delta table, executes a distributed SQL aggregation, and displays the result.

### **6.3 Delta Lake – the storage management layer**

As explained earlier, Delta Lake adds transactional table management on top of Parquet files.

In Databricks, Delta is a major foundation for the lakehouse.

For example:

```
orders.write \    .format("delta") \    .mode("append") \    .save("/mnt/data/bronze/orders")
```

This writes data in Delta format.

You can also create a managed or external Delta table and query it using SQL.

The important point is that Spark handles distributed processing, while Delta Lake manages reliable table storage and transactions.

They work together, but they are not the same technology.

### **6.4 Unity Catalog – governance and data management**

Imagine a company has 100 data engineers and analysts.

Different teams work with different datasets.

The company needs to manage:

- Who can access customer data?
- Who can modify financial tables?
- Which datasets exist?
- Where are the datasets stored?
- Which tables depend on other tables?
- Where did a particular report's data originate?

This is where Unity Catalog comes in.

Unity Catalog provides centralized governance for data and AI assets in Databricks.

It supports capabilities such as:

- Cataloguing tables and other data assets.
- Access control and permissions.
- Data discovery.
- Data lineage.
- Auditing.
- Centralized governance across supported workspaces.

A common Unity Catalog naming structure is:

```
catalog.schema.table
```

For example:

```
ecommerce.silver.orders
```

Here:

- `ecommerce` is the catalog.
- `silver` is the schema.
- `orders` is the table.

This provides a logical way to organize and discover data.

### **6.5 How Bronze, Silver, and Gold work in Databricks**

Let's connect the full architecture using the e-commerce example.

**Bronze – Ingestion**

Suppose an API sends order information every hour.

A pipeline ingests the incoming records and writes them into a Bronze Delta table.

```
raw_orders = spark.read.json(    "/mnt/source/orders/")raw_orders.write \    .format("delta") \    .mode("append") \    .save("/mnt/bronze/orders")
```

The objective is to retain the incoming data with minimal transformation.

**Silver – Transformation**

Now the data engineer cleans and validates the records.

```
from pyspark.sql.functions import colclean_orders = (    raw_orders    .dropDuplicates(["order_id"])    .withColumn("amount", col("amount").cast("decimal(12,2)"))    .filter(col("order_id").isNotNull()))
```

The cleaned dataset is written into Silver.

```
clean_orders.write \    .format("delta") \    .mode("overwrite") \    .save("/mnt/silver/orders")
```

This is a simplified illustration. Production pipelines need to account for incremental processing, late-arriving records, schema changes, and safe replacement or merge strategies.

**Gold – Business transformation**

Now the company wants total revenue by city.

It joins orders with customer information and aggregates the results.

```
gold_sales = (    clean_orders    .groupBy("city")    .sum("amount"))
```

The resulting dataset can be stored as a Gold Delta table and used by dashboards.

The overall process is:

```
API / Database
      |
      v
   BRONZE
  Raw Orders
      |
      v
   SILVER
Clean Orders
      |
      v
    GOLD
Revenue by City
      |
      v
 Power BI / SQL / Reports
```

This is the practical connection between the data lake, lakehouse, Spark, Delta Lake, and Databricks.

# **7. Important terms to understand alongside these architectures**

These concepts appear frequently in data engineering projects.

### **Data ingestion vs data processing**

They are not the same.

**Data ingestion** means bringing data from a source into your data platform.

Example: Copying orders from PostgreSQL into cloud storage.

**Data processing** means performing operations on the ingested data.

Example: Removing duplicates, correcting data types, joining customer information, and calculating revenue.

A data pipeline often performs both.

### **Data catalog vs data storage**

Storage holds the actual data.

A catalog maintains information about datasets and their organization.

For example:

- Storage: A Parquet file containing order records.
- Catalog: Information that identifies the table, its schema, its location, and its ownership.

A catalog helps users discover and manage data without manually searching through storage directories.

### **Metadata**

Metadata means data about data.

For an orders table, metadata might include:

```
Table name: orders
Format: Delta
Location: Cloud storage path
Columns:
    order_id: integer
    customer_id: string
    amount: decimal
Owner: Sales data team
Last updated: 2026-12-13
```

Metadata helps systems understand, organize, and manage datasets.

### **Data lineage**

Data lineage describes where data came from and how it was transformed.

Suppose a dashboard displays monthly revenue.

The lineage might be:

```
PostgreSQL Orders
        |
        v
Bronze Orders
        |
        v
Silver Orders
        |
        v
Gold Monthly Revenue
        |
        v
Power BI Dashboard
```

If the dashboard displays incorrect revenue, lineage helps engineers trace the problem back through the pipeline.

### **Data partitioning**

Partitioning means dividing a large dataset into smaller logical or physical groups based on a chosen column or key.

For example, a table containing five years of orders could be organized by year and month.

```
orders/
    year=2024/
        month=01/
        month=02/
    year=2025/
        month=01/
        month=02/
    year=2026/
        month=01/
        month=02/
```

If a query only needs December 2026, the processing engine may be able to skip unrelated partitions.

This is called partition pruning.

However, partitioning must be designed carefully. Too many small partitions can create performance problems.

# **8. Final understanding: How to choose between them**

| Business requirement                                 | Suitable architecture  |
| ---------------------------------------------------- | ---------------------- |
| Structured business reporting                        | Data warehouse         |
| Store raw data from many different sources           | Data lake              |
| Store images, logs, JSON, CSV, and other formats     | Data lake              |
| Train machine learning models using diverse datasets | Data lake or lakehouse |
| Reliable analytical tables with updates and deletes  | Data lakehouse         |
| BI reporting and SQL analytics                       | Warehouse or lakehouse |
| Combine streaming, batch, SQL, and ML on shared data | Data lakehouse         |

The key differences to retain are:

- **Data warehouse:** Organizes integrated, structured data for reliable business analysis.
- **Data lake:** Stores large amounts of diverse data, often in its original form.
- **Data lakehouse:** Combines flexible lake storage with transactional, schema, and table-management capabilities.

And remember these technology relationships:

| Technology                          | What it does                                                |
| ----------------------------------- | ----------------------------------------------------------- |
| Amazon S3 / Azure Data Lake Storage | Stores data                                                 |
| Apache Spark                        | Processes data in a distributed manner                      |
| Parquet                             | Stores data in columnar files                               |
| Delta Lake                          | Adds transactions and table management                      |
| Databricks                          | Provides a platform for data engineering, analytics, and AI |
| Unity Catalog                       | Provides data governance and cataloguing                    |
| Power BI / Tableau                  | Provides dashboards and visualization                       |

**The central idea:** A data lake tells us where and how to store large amounts of diverse data. A data warehouse tells us how to organize structured data for analytical queries. A lakehouse brings these approaches together so that the same underlying data platform can support reliable data engineering, SQL analytics, streaming, and machine learning.