# **Big Data File Formats – All 6 Important Formats**

In data engineering, data is stored in different file formats depending on how the data will be processed, queried, transferred, or consumed.

For example, imagine an e-commerce company storing millions of order records:

| order_id | customer_id | amount | payment_type |
| -------- | ----------- | ------ | ------------ |
| 101      | C01         | 500    | UPI          |
| 102      | C02         | 800    | Card         |
| 103      | C03         | 300    | UPI          |

The same data can be stored in different formats, such as CSV, JSON, Parquet, ORC, Avro, and Text.

Each format has different strengths. Some are easy for humans to read, some are efficient for analytics, and others are designed for data exchange.

Let's understand six important formats.

## **1. CSV (Comma-Separated Values)**

CSV is one of the simplest ways to store structured data.

Each line represents a record, and commas separate individual values.

Example:

```
order_id,customer_id,amount,payment_type
101,C01,500,UPI
102,C02,800,Card
103,C03,300,UPI
```

**How it works**

- Each row represents one record.
- Each column represents one field.
- Values are separated by commas.
- The first row often contains column names.

**Advantages**

- Easy to read and understand.
- Supported by almost every programming language and database.
- Useful for sharing datasets and importing/exporting data.

**Limitations**

CSV does not store data types explicitly.

For example:

```
101,500
102,800
```

When reading this file, the application must determine whether `101` is an integer, string, or something else.

It also does not efficiently store nested structures, schema information, or relationships between fields.

**Where it is used:** Small datasets, data exports, simple integrations, and exchanging data between applications.

## **2. JSON (JavaScript Object Notation)**

JSON stores data as key-value pairs.

Unlike CSV, JSON can represent nested and hierarchical data.

Example:

```
{
  "order_id": 101,
  "customer": {
    "customer_id": "C01",
    "name": "Rahul"
  },
  "amount": 500,
  "payment_type": "UPI"
}
```

**How it works**

Each record is represented as an object containing fields and values.

It supports:

- Strings
- Numbers
- Booleans
- Arrays
- Objects inside other objects
- Null values

For example, an order can contain multiple products:

```
{
  "order_id": 101,
  "products": [
    {"name": "Laptop", "quantity": 1},
    {"name": "Mouse", "quantity": 2}
  ]
}
```

This is difficult to represent naturally in a simple CSV file.

**Advantages**

- Supports nested and complex data.
- Easy for applications to exchange data.
- Human-readable.
- Commonly used in REST APIs.

**Limitations**

- Repeats field names across records, increasing storage size.
- Parsing large JSON files can require significant memory and processing.
- Usually less efficient than columnar formats for analytical queries.

**Where it is used:** REST APIs, application data, logs, and semi-structured data ingestion.

## **3. Avro**

Avro is a **row-oriented binary file format** developed in the Hadoop ecosystem.

It is designed for storing and exchanging structured data, especially when the structure needs to evolve over time.

Unlike CSV and JSON, Avro uses a schema to describe the structure and data types.

Example Avro schema:

```
{
  "type": "record",
  "name": "Order",
  "fields": [
    {"name": "order_id", "type": "int"},
    {"name": "customer_id", "type": "string"},
    {"name": "amount", "type": "double"}
  ]
}
```

This schema tells the system that:

- `order_id` is an integer.
- `customer_id` is a string.
- `amount` is a double.

The actual records are stored in binary form rather than as readable JSON text.

**Why is Avro row-oriented?**

Imagine storing three records:

```
Order 1: 101, C01, 500
Order 2: 102, C02, 800
Order 3: 103, C03, 300
```

Avro stores the fields of each record together.

When reading a record, the system can retrieve its fields as a unit.

This makes Avro useful when applications process complete records rather than repeatedly scanning individual columns.

**Schema evolution in Avro**

Suppose the original schema contains:

```
order_id
customer_id
amount
```

Later, the company wants to add a new field:

```
delivery_status
```

Avro supports schema evolution through reader and writer schemas, with compatibility rules.

For example, a new reader can read older records if a newly added field has an appropriate default value.

This helps applications continue working even when the data structure changes.

**Advantages**

- Efficient binary serialization.
- Supports schema evolution.
- Good for complete-record processing.
- Useful for data exchange between distributed systems.

**Where it is used:** Kafka message serialization, data ingestion, event pipelines, and Hadoop-based systems.

## **4. Parquet**

Parquet is a **columnar storage format** designed primarily for analytical workloads.

This is one of the most important formats in modern data engineering.

Let's understand why.

Imagine a table containing millions of records:

| order_id | customer_id | amount | payment_type |
| -------- | ----------- | ------ | ------------ |
| 101      | C01         | 500    | UPI          |
| 102      | C02         | 800    | Card         |
| 103      | C03         | 300    | UPI          |
| 104      | C04         | 900    | Card         |

Suppose you want to calculate only the total amount:

```
SELECT SUM(amount)
FROM orders;
```

You only need the `amount` column.

### **Row-oriented vs column-oriented storage**

In row-oriented storage, values are organized record by record:

```
101, C01, 500, UPI
102, C02, 800, Card
103, C03, 300, UPI
104, C04, 900, Card
```

In column-oriented storage, values are organized column by column:

```
order_id:     101, 102, 103, 104
customer_id:  C01, C02, C03, C04
amount:       500, 800, 300, 900
payment_type: UPI, Card, UPI, Card
```

Parquet organizes data into column chunks, allowing an analytical engine to read only the required columns.

For the query above, it can avoid reading `order_id`, `customer_id`, and `payment_type`.



Important advantage

&#x20;This reduces unnecessary disk I/O and can significantly improve analytical query performance.



### **Why compression works well in Parquet**

Consider this column:

```
payment_type:
UPI, Card, UPI, UPI, Card, UPI, Card
```

The same values appear repeatedly.

Columnar formats can use techniques such as:

- Dictionary encoding: store each distinct value once and represent occurrences using compact IDs.
- Run-length encoding: represent consecutive repeated values as a value and its repetition count.
- Compression algorithms such as Snappy, Gzip, and Zstandard.

For example, instead of repeatedly storing the text `UPI`, the file can store a dictionary:

```
0 = UPI
1 = Card
```

Then the data can be represented as:

```
0, 1, 0, 0, 1, 0, 1
```

This can reduce storage size and the amount of data read from disk.

### **Other important Parquet features**

- Supports nested data structures.
- Stores schema information.
- Supports compression and encoding.
- Supports predicate pushdown and statistics-based filtering.

For example:

```
SELECT *
FROM orders
WHERE amount > 700;
```

Parquet stores statistics such as minimum and maximum values for column chunks. A query engine can use those statistics to skip chunks that cannot contain matching records.

**Where it is used:** Apache Spark, Databricks, data lakes, Amazon S3, Azure Data Lake Storage, and analytical warehouses.

## **5. ORC (Optimized Row Columnar)**

ORC is also a **columnar storage format**, similar to Parquet.

It was initially developed for the Hadoop ecosystem, particularly to improve analytical query performance in Apache Hive.

ORC stores data column by column rather than record by record.

It also provides:

- Compression.
- Encoding.
- Column-level statistics.
- Indexes and lightweight indexes for skipping irrelevant data.
- Support for complex data types.

### **How ORC helps**

Suppose a table contains 100 million records, but a query needs only the `amount` column.

ORC allows the query engine to read that column instead of loading every field.

It can also use statistics and indexes to skip data that does not satisfy the query conditions.

### **Parquet vs ORC**

Both formats are designed for analytical workloads.

| Feature        | Parquet                           | ORC                                     |
| -------------- | --------------------------------- | --------------------------------------- |
| Storage        | Columnar                          | Columnar                                |
| Main strength  | Broad analytics ecosystem support | Strong Hive-oriented analytical support |
| Compression    | Multiple codecs                   | Multiple codecs                         |
| Statistics     | Yes                               | Yes                                     |
| Schema support | Yes                               | Yes                                     |
| Common usage   | Spark, Databricks, data lakes     | Hive, Hadoop, analytics                 |

Neither is universally faster. Performance depends on the engine, query patterns, data types, compression settings, and file layout.

**Where it is used:** Apache Hive, Hadoop, Spark, and analytical data storage.

## **6. Plain Text (TXT)**

Text files store information as readable characters.

Example:

```
Order 101 - Customer C01 - Amount 500
Order 102 - Customer C02 - Amount 800
Order 103 - Customer C03 - Amount 300
```

Unlike CSV, there is no required column structure or delimiter convention.

The application must understand how the information is organized.

**Advantages**

- Very simple.
- Human-readable.
- Useful for logs and unstructured information.
- Easy to create and inspect.

**Limitations**

- No standard schema.
- Difficult to query structured fields efficiently.
- Requires parsing logic.
- Usually inefficient for large-scale analytical workloads.

**Where it is used:** Application logs, configuration files, simple text records, and debugging information.

## **Why columnar formats matter in Big Data**

This is the most important concept to understand from these six formats.

Consider a table with 100 columns and 100 million rows.

Suppose an analytical query needs only three columns:

```
SELECT customer_id, amount, payment_type
FROM orders;
```

With a row-oriented format, the engine may need to read records containing all 100 columns, even though it needs only three.

With a columnar format such as Parquet or ORC, the engine can read just those three columns.

This provides three major benefits:

1. **Less disk I/O:** The system reads less unnecessary data.
2. **Better compression:** Similar values are stored together, making encoding and compression more effective.
3. **Faster analytical queries:** Less data needs to be read and processed.

Columnar formats are especially useful for OLAP (Online Analytical Processing), where queries often scan large datasets but use only a few columns.

However, columnar formats are not automatically best for every workload. If an application frequently retrieves or updates individual complete records, a row-oriented approach may be more appropriate.

## **Understanding compression**

Compression reduces the amount of storage needed to save data.

Imagine storing 1 TB of raw data. With compression, the stored size might become significantly smaller, depending on the data and compression algorithm.

Why does compression matter in Big Data?

- Less storage space is required.
- Less data needs to travel across the network.
- Less data may need to be read from storage.
- Cloud storage and data transfer costs can decrease.

Some commonly used compression algorithms include:

| Algorithm        | Characteristics                             |
| ---------------- | ------------------------------------------- |
| Snappy           | Fast compression and decompression          |
| Gzip             | Often better compression, but slower        |
| Zstandard (Zstd) | Good balance of compression ratio and speed |
| LZ4              | Very fast compression and decompression     |

Compression is not the same as file format. Parquet and ORC are file formats; Snappy, Gzip, and Zstandard are compression algorithms that can be used with them.

## **Understanding schema evolution**

A schema defines the structure of your data: field names, data types, and sometimes constraints.

Suppose your original order schema is:

```
order_id: integer
customer_id: string
amount: double
```

After a few months, the company decides to add:

```
delivery_status: string
```

Now the schema has changed.

This is called **schema evolution**.

It matters because data pipelines run continuously, and the structure of incoming data can change over time.

Common schema changes include:

- Adding a new column.
- Removing a column.
- Renaming a column.
- Changing a data type.
- Changing whether a field is optional or required.

Different formats handle these changes differently.

| Format  | Schema support and evolution                                                        |
| ------- | ----------------------------------------------------------------------------------- |
| CSV     | No built-in schema; handled by the application                                      |
| JSON    | Flexible structure, but no enforced built-in schema                                 |
| Avro    | Strong schema support and explicit reader/writer compatibility                      |
| Parquet | Stores schema metadata; evolution depends on readers and writers                    |
| ORC     | Stores schema metadata; supports schema evolution with compatibility considerations |
| TXT     | No built-in schema                                                                  |

One important distinction: supporting schema evolution does not mean every schema change is automatically safe. Renaming a field or changing an integer into a string, for example, may require additional handling.

## **Final comparison of all six formats**

| Format  | Storage style        | Schema                 | Best suited for                 |
| ------- | -------------------- | ---------------------- | ------------------------------- |
| CSV     | Text, row-based      | No built-in schema     | Simple structured data exchange |
| JSON    | Text, document-based | Flexible, not enforced | APIs and semi-structured data   |
| Avro    | Row-oriented binary  | Yes                    | Serialization and data exchange |
| Parquet | Columnar binary      | Yes                    | Large-scale analytics           |
| ORC     | Columnar binary      | Yes                    | Hive and analytical workloads   |
| TXT     | Plain text           | No                     | Logs and unstructured text      |

**The practical takeaway for data engineering:**

- CSV and JSON are common at the data ingestion and application integration stages.
- Avro is useful when exchanging complete structured records and streaming events.
- Parquet and ORC are useful when storing large datasets for analytical queries.
- TXT is useful for simple text and log data.

In modern data engineering, Parquet is a particularly common choice for analytical storage in data lakes and Spark-based pipelines. Avro is also widely used for event serialization, especially in streaming architectures.