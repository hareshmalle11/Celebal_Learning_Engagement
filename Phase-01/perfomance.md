# **Performance Basics in SQL and Data Warehousing**

Performance optimization means making database queries run faster while using fewer system resources such as CPU, memory, and disk I/O.

When working with large datasets in an EDW (Enterprise Data Warehouse), a query may need to scan millions of records. Techniques such as **indexing, query execution plans, and partitioning** help improve query performance.

## **1. Indexing Basics**

An index is a data structure that helps a database find records faster without scanning the entire table.

Think of an index in a book. Instead of reading every page to find a topic, you check the index to find the page number directly.

**Example:**

Consider an `Employees` table containing 1 million records.

```
SELECT *
FROM Employees
WHERE employee_id = 500;
```

Without an index, the database may perform a full table scan, checking records until it finds the matching employee.

We can create an index:

```
CREATE INDEX idx_employee_id
ON Employees(employee_id);
```

Now, the database can use the index to locate the employee more efficiently.

**How an index works:**

- The database maintains a separate data structure containing indexed column values and references to the corresponding rows.
- When a query searches using an indexed column, the database can use this structure to locate matching records.
- This reduces the amount of data that may need to be scanned.

**Common types of indexes:**

| Index type      | Explanation                                                                                 |
| --------------- | ------------------------------------------------------------------------------------------- |
| B-tree index    | Organizes values in a sorted tree structure; commonly used for equality and range searches. |
| Hash index      | Uses a hash function to locate values; generally useful for equality searches.              |
| Composite index | Created using multiple columns.                                                             |
| Unique index    | Prevents duplicate values in the indexed column or combination of columns.                  |

**Composite index example:**

```
CREATE INDEX idx_dept_salary
ON Employees(department_id, salary);
```

This index can help queries that filter by `department_id`, or by both `department_id` and `salary`. The column order matters.

**Advantages:**

- Speeds up data retrieval.
- Helps filtering, searching, and joining.
- Can improve sorting and grouping in suitable situations.

**Disadvantages:**

- Requires additional storage.
- INSERT, UPDATE, and DELETE operations may become slower because indexes also need maintenance.
- Creating too many indexes can negatively affect performance.

**Important:** Indexes are useful when queries frequently search, filter, or join using particular columns. They are not automatically beneficial for every column or every query.

## **2. Query Execution Plans (EXPLAIN)**

A query execution plan describes how the database intends to execute an SQL query.

When we write an SQL query, the database does not necessarily execute it exactly in the order we write it. Instead, the query optimizer examines different execution strategies and chooses one based on estimated cost and available information.

**Example:**

```
SELECT *
FROM Employees
WHERE department_id = 10;
```

To understand how the database plans to execute this query, we can use:

```
EXPLAIN
SELECT *
FROM Employees
WHERE department_id = 10;
```

The database displays an execution plan containing information about how it expects to retrieve the data.

**Important execution plan operations:**

| Operation  | Meaning                                                                          |
| ---------- | -------------------------------------------------------------------------------- |
| Table Scan | Reads records from a table, potentially the entire table.                        |
| Index Scan | Uses an index to retrieve matching records.                                      |
| Index Seek | Directly searches an index for matching values (terminology varies by database). |
| Join       | Combines records from multiple tables.                                           |
| Sort       | Arranges records in a particular order.                                          |
| Aggregate  | Performs operations such as SUM, COUNT, and AVG.                                 |

**Example: Table Scan vs Index Scan**

Suppose an Employees table has 1 million records.

- **Table Scan:** The database may examine all 1 million records to find employees belonging to department 10.
- **Index Scan/Seek:** If a suitable index exists, the database may locate matching employees by using the index instead of examining every record.

The second approach can be faster, depending on how many records match and the database's execution strategy.

**EXPLAIN ANALYZE:**

Some databases support `EXPLAIN ANALYZE`.

```
EXPLAIN ANALYZE
SELECT *
FROM Employees
WHERE department_id = 10;
```

The difference is:

- `EXPLAIN` generally shows the planned execution strategy.
- `EXPLAIN ANALYZE` actually executes the query and provides runtime information, such as actual execution time and rows processed.

**Why is EXPLAIN important?**

- Helps identify slow operations.
- Shows whether indexes are being used.
- Helps identify expensive joins and table scans.
- Helps understand where query performance can be improved.

**Important:** A query that uses an index is not always faster than a table scan. For example, when a query needs most of the table's records, scanning the table may be more efficient.

## **3. Partitioning Concepts**

Partitioning is a technique of dividing a large table into smaller, manageable parts called partitions.

The table is logically treated as one table, but its data is stored in separate partitions based on a selected column or rule.

Think of a large file containing 10 years of sales records. Instead of keeping all records in one large section, we can organize them year-wise.

**Example:**

Consider a Sales table containing 100 million records from 2020 to 2026.

Without partitioning, all records are stored as one large table.

With partitioning, we can divide the table based on the sale date:

| Partition  | Records                 |
| ---------- | ----------------------- |
| Sales_2024 | Sales records from 2024 |
| Sales_2025 | Sales records from 2025 |
| Sales_2026 | Sales records from 2026 |

Now consider this query:

```
SELECT *
FROM Sales
WHERE sale_date >= '2025-01-01'
  AND sale_date < '2026-01-01';
```

If the table is partitioned by date, the database may read only the 2025 partition instead of scanning all partitions.

This is called **partition pruning** (or partition elimination).

**Types of partitioning:**

| Type                   | Explanation                                                   | Example                                            |
| ---------------------- | ------------------------------------------------------------- | -------------------------------------------------- |
| Range partitioning     | Divides data based on ranges of values.                       | Sales by year or month.                            |
| List partitioning      | Divides data based on specific values.                        | Sales by region: North, South, East, West.         |
| Hash partitioning      | Uses a hash function to distribute records across partitions. | Distributing customer records across 4 partitions. |
| Composite partitioning | Combines two partitioning methods.                            | Partition by year and then by region.              |

**Advantages:**

- Improves query performance when queries access only selected partitions.
- Makes large tables easier to manage.
- Helps with data loading, archiving, and deletion.
- Can improve maintenance operations.

**Disadvantages:**

- Requires proper partition design.
- Queries that access all partitions may not become faster.
- Poor partitioning choices can create uneven data distribution.
- Managing partitions adds complexity.

**Important:** Partitioning and indexing are different.

- Indexing helps locate specific records within a table.
- Partitioning divides a large table into smaller logical sections.
- Both can be used together to improve query performance.

## **Quick Comparison**

| Concept      | Main purpose                                 | Example                                           |
| ------------ | -------------------------------------------- | ------------------------------------------------- |
| Indexing     | Find records faster                          | Index on `employee_id`                            |
| EXPLAIN      | Understand how a query executes              | Check whether a query uses an index or table scan |
| Partitioning | Divide large tables into manageable sections | Sales data divided by year                        |

## **How These Three Work Together in an EDW**

Imagine an EDW containing billions of sales records.

1. **Partitioning:** Sales records are divided by year or month so queries can access only the required periods.
2. **Indexing:** Indexes help locate specific records or values within supported database systems.
3. **EXPLAIN:** The execution plan helps engineers understand how queries are executed and identify performance problems.

The main goal is to reduce unnecessary data scanning, improve data retrieval, and make analytical queries execute efficiently.

**Remember these three points:**

- Indexing = Faster searching.
- EXPLAIN = Understanding query execution.
- Partitioning = Dividing large tables for efficient access and management.