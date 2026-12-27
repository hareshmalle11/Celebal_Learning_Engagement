# **PySpark DataFrames – Learning Roadmap**

Now we'll move from RDDs to **DataFrames**.

An RDD works with individual records, whereas a DataFrame organizes data into named columns and rows, similar to a database table.

We'll learn DataFrames through practical experiments and inspect their execution in Spark UI.

## **1. Creating DataFrames**

| Operation              | Input                | Output    | How it works                            |
| ---------------------- | -------------------- | --------- | --------------------------------------- |
| `createDataFrame()`    | List, RDD, schema    | DataFrame | Creates a DataFrame from existing data. |
| `spark.read.csv()`     | CSV file             | DataFrame | Reads CSV data.                         |
| `spark.read.json()`    | JSON file            | DataFrame | Reads JSON data.                        |
| `spark.read.parquet()` | Parquet file         | DataFrame | Reads Parquet data.                     |
| `spark.read.text()`    | Text file            | DataFrame | Reads text as rows.                     |
| `spark.read.format()`  | File format and path | DataFrame | Reads data using a specified format.    |

## **2. Understanding DataFrames and Schema**

| Operation       | What it does                          |
| --------------- | ------------------------------------- |
| `show()`        | Displays records.                     |
| `printSchema()` | Displays column names and data types. |
| `columns`       | Returns column names.                 |
| `dtypes`        | Returns column names and data types.  |
| `schema`        | Returns the complete schema.          |
| `describe()`    | Provides summary statistics.          |
| `summary()`     | Provides statistical summaries.       |
| `head()`        | Returns the first row or rows.        |
| `first()`       | Returns the first row.                |
| `take()`        | Returns a specified number of rows.   |

## **3. Selecting and Filtering**

| Operation             | What it does                                  |
| --------------------- | --------------------------------------------- |
| `select()`            | Selects columns.                              |
| `selectExpr()`        | Selects columns using SQL expressions.        |
| `filter()`            | Filters rows using conditions.                |
| `where()`             | Same as filter.                               |
| `drop()`              | Removes columns.                              |
| `withColumn()`        | Creates or replaces a column.                 |
| `withColumnRenamed()` | Renames a column.                             |
| `alias()`             | Gives a DataFrame or column an alias.         |
| `distinct()`          | Removes duplicate rows.                       |
| `dropDuplicates()`    | Removes duplicates based on selected columns. |

## **4. Sorting and Limiting**

| Operation                | What it does                                     |
| ------------------------ | ------------------------------------------------ |
| `orderBy()`              | Sorts records.                                   |
| `sort()`                 | Sorts records.                                   |
| `sortWithinPartitions()` | Sorts records within each partition.             |
| `limit()`                | Restricts the number of rows.                    |
| `orderBy().limit()`      | Gets the top or bottom records based on sorting. |

## **5. Aggregations and Grouping**

| Operation        | What it does                       |
| ---------------- | ---------------------------------- |
| `groupBy()`      | Groups records by columns.         |
| `agg()`          | Performs multiple aggregations.    |
| `count()`        | Counts rows or grouped records.    |
| `sum()`          | Calculates sum.                    |
| `avg()`          | Calculates average.                |
| `min()`          | Finds minimum.                     |
| `max()`          | Finds maximum.                     |
| `mean()`         | Calculates mean.                   |
| `collect_list()` | Collects values into a list.       |
| `collect_set()`  | Collects unique values into a set. |

## **6. Joins**

| Operation       | What it does                              |
| --------------- | ----------------------------------------- |
| `join()`        | Joins two DataFrames.                     |
| Inner join      | Returns matching records.                 |
| Left join       | Keeps all left-side records.              |
| Right join      | Keeps all right-side records.             |
| Full outer join | Keeps records from both sides.            |
| Left semi join  | Returns matching left-side records only.  |
| Left anti join  | Returns non-matching left-side records.   |
| Cross join      | Produces combinations of both DataFrames. |

## **7. Missing and Duplicate Data**

| Operation     | What it does                             |
| ------------- | ---------------------------------------- |
| `isNull()`    | Checks for null values.                  |
| `isNotNull()` | Checks for non-null values.              |
| `fillna()`    | Replaces null values.                    |
| `dropna()`    | Removes rows containing null values.     |
| `replace()`   | Replaces specified values.               |
| `na`          | Provides missing-value handling methods. |

## **8. Working with Columns and Data Types**

| Operation             | What it does                              |
| --------------------- | ----------------------------------------- |
| `cast()`              | Changes a column's data type.             |
| `when()`              | Applies conditional logic.                |
| `otherwise()`         | Defines the alternative condition result. |
| `concat()`            | Combines columns or strings.              |
| `concat_ws()`         | Combines strings with a separator.        |
| `split()`             | Splits strings.                           |
| `substring()`         | Extracts part of a string.                |
| `length()`            | Gets string length.                       |
| `trim()`              | Removes surrounding spaces.               |
| `upper()` / `lower()` | Changes string case.                      |
| `regexp_replace()`    | Replaces text using regular expressions.  |

## **9. Date and Time Operations**

| Operation                      | What it does                         |
| ------------------------------ | ------------------------------------ |
| `current_date()`               | Gets current date.                   |
| `current_timestamp()`          | Gets current timestamp.              |
| `to_date()`                    | Converts to date.                    |
| `to_timestamp()`               | Converts to timestamp.               |
| `datediff()`                   | Calculates difference between dates. |
| `date_add()`                   | Adds days to a date.                 |
| `date_sub()`                   | Subtracts days from a date.          |
| `year()` / `month()` / `day()` | Extracts date components.            |
| `date_format()`                | Formats date values.                 |

## **10. Window Functions**

| Operation              | What it does                      |
| ---------------------- | --------------------------------- |
| `Window.partitionBy()` | Defines window groups.            |
| `Window.orderBy()`     | Defines ordering inside a window. |
| `row_number()`         | Assigns sequential row numbers.   |
| `rank()`               | Assigns ranks with gaps for ties. |
| `dense_rank()`         | Assigns ranks without gaps.       |
| `lag()`                | Gets a previous row's value.      |
| `lead()`               | Gets a following row's value.     |
| `sum().over()`         | Calculates window-based sum.      |
| `avg().over()`         | Calculates window-based average.  |

## **11. Combining DataFrames**

| Operation       | What it does                                          |
| --------------- | ----------------------------------------------------- |
| `union()`       | Combines rows from two DataFrames by position.        |
| `unionByName()` | Combines rows by column name.                         |
| `intersect()`   | Returns common rows.                                  |
| `subtract()`    | Returns rows present in the first but not the second. |
| `exceptAll()`   | Returns row differences while preserving duplicates.  |

## **12. DataFrame Partitions and Execution**

| Operation / Concept      | What it does                                         |
| ------------------------ | ---------------------------------------------------- |
| `repartition()`          | Redistributes data into partitions.                  |
| `coalesce()`             | Reduces the number of partitions.                    |
| `rdd.getNumPartitions()` | Gets the partition count through the underlying RDD. |
| `explain()`              | Displays the execution plan.                         |
| `cache()`                | Marks a DataFrame for caching.                       |
| `persist()`              | Stores a DataFrame using a selected storage level.   |
| `unpersist()`            | Removes cached or persisted data.                    |
| `checkpoint()`           | Materializes data to a checkpoint location.          |

## **13. Advanced Spark Execution Concepts**

These are particularly important for understanding what happens behind DataFrame operations.

1. Logical plan
2. Unresolved logical plan
3. Analyzed logical plan
4. Optimized logical plan
5. Physical plan
6. Catalyst Optimizer
7. Predicate pushdown
8. Projection pruning
9. Constant folding
10. Whole-stage code generation
11. Tungsten execution engine
12. Adaptive Query Execution (AQE)
13. Shuffle exchanges
14. Broadcast joins
15. Sort-merge joins
16. Hash aggregation
17. DataFrame caching and storage
18. Spark SQL UI

**Learning approach:** We'll take one operation at a time. For each experiment, we'll use a runnable program, understand its input and output, and inspect the Spark UI to see jobs, stages, tasks, partitions, and execution plans.

We'll start with **creating a DataFrame and understanding its schema**.