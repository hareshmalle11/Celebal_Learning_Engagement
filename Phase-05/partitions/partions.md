# **PySpark Partitions – Detailed Explanation**

Let's understand partitions from the ground up, using your 16-logical-core laptop and PySpark experiments.

The most important thing to understand is:

**A partition is a piece of data. A task is the work Spark performs on that piece of data. A CPU core is a processing resource that can execute a task.**

These three things are related, but they are not the same.

## **1. What exactly is a partition?**

Imagine you have an employee DataFrame containing 100,000 records.

If Spark keeps all the data as one single partition, one task may need to process all 100,000 records.

Instead, Spark can divide the data into smaller partitions.

For example, let's divide 100 records into 4 partitions.

**Original DataFrame**

# **1**

25 rows

# **2**

25 rows

# **3**

25 rows

# **4**

25 rows

100 records divided into 4 partitions

**How Spark processes them**

**Partition 0**

Task 0

Rows 1–25

**Partition 1**

Task 1

Rows 26–50

**Partition 2**

Task 2

Rows 51–75

**Partition 3**

Task 3

Rows 76–100

Spark can process these partitions independently, which allows parallel processing.

However, Spark does not promise that every partition contains exactly 25 records. That is just our example.

## **2. Why do we need partitions?**

Suppose you have 1 million records.

You want to calculate total sales.

Without distributed processing:

```plaintext
1,000,000 records
       |
       v
One processing unit
       |
       v
Calculate total sales
```

With Spark and 4 partitions:

```plaintext
             1,000,000 records
                     |
             Divide into 4
                     |
       +-------------+-------------+
       |             |             |
       v             v             v
   Partition 0   Partition 1   Partition 2   Partition 3
   250K rows     250K rows     250K rows     250K rows
       |             |             |             |
       v             v             v             v
     Task 0        Task 1        Task 2        Task 3
       |             |             |             |
       +-------------+-------------+-------------+
                     |
              Combine results
                     |
                     v
              Total sales
```

Each task can calculate a partial total. Spark combines the partial totals to produce the final answer.

This is one of the main reasons Spark uses partitions.

## **3. Partition vs Task vs Stage vs Job vs CPU core**

This is probably the most important relationship to understand.

| Term      | Meaning                                                         | Example                           |
| --------- | --------------------------------------------------------------- | --------------------------------- |
| Partition | Chunk of data                                                   | 1,000 records                     |
| Task      | Work performed on a partition                                   | Calculate sales for those records |
| Stage     | Group of tasks that can run without crossing a shuffle boundary | 4 tasks                           |
| Job       | Execution triggered by an action                                | `df.show()`                       |
| CPU core  | Hardware processing resource                                    | Ryzen CPU core                    |

Let's take a practical example.

You have:

- 16 partitions
- 16 tasks in a stage
- 4 available task slots

**16 tasks, 4 running concurrently**

Wave 1

T0

T1

T2

T3

Wave 2

T4

T5

T6

T7

Wave 3

T8

T9

T10

T11

Wave 4

T12

T13

T14

T15

Illustration: four task slots process four waves of tasks.

This means:

- 16 partitions create 16 tasks for this stage.
- Only 4 tasks run simultaneously in this example.
- Once those tasks finish, Spark schedules the next tasks.
- All 16 tasks belong to the same stage.

With your `.master("local[*]")`, Spark can use the available logical CPU cores, subject to resources and scheduling. It does not guarantee 16 simultaneous tasks in every situation.

## **4. How does Spark create partitions?**

Partitions can be created in different ways.

### **A. Creating DataFrames from Python data**

For example:

```python
data = [
    (1, "Ravi", 45000),
    (2, "Priya", 35000),
    (3, "Kiran", 55000)
]

rdd = spark.sparkContext.parallelize(data, 4)
df = spark.createDataFrame(rdd)
```

Here:

- `parallelize(data, 4)` requests 4 partitions.
- `createDataFrame()` creates a DataFrame from that RDD.
- You can inspect its partition count using:

```python
print(df.rdd.getNumPartitions())
```

### **B. Reading CSV files**

```python
df = spark.read.csv(
    "employees.csv",
    header=True,
    inferSchema=True
)
```

Spark determines input partitions based on the file layout, file sizes, format, compression and file-source configuration.

For example:

- One large splittable CSV file can be read by multiple partitions.
- Multiple small files may be grouped into fewer scan partitions.

**One file does not always equal one partition.**

## **5. What happens when you perform transformations?**

This is where partitions become especially interesting.

Let's use an employee DataFrame with 4 partitions.

### **Operation 1:&#x20;**`select()`

```python
df2 = df.select("name", "salary")
```

You are selecting only two columns.

Typically:

```plaintext
Before: 4 partitions
After:  4 partitions
```

Why? Spark does not need to redistribute rows to select columns.

This is normally a narrow transformation.

### **Operation 2:&#x20;**`filter()`

```python
df2 = df.filter(df.salary > 40000)
```

Suppose the original partition distribution is:

| Partition | Before filter | After filter |
| --------- | ------------- | ------------ |
| 0         | 25            | 15           |
| 1         | 25            | 20           |
| 2         | 25            | 10           |
| 3         | 25            | 18           |
| **Total** | **100**       | **63**       |

Notice something important:

The number of rows changed, but the partition count remained 4.

Some partitions may even contain zero records after filtering.

This is also normally a narrow transformation.

### **Operation 3:&#x20;**`groupBy()`

```python
df2 = df.groupBy("department").count()
```

Suppose employees belonging to the same department are spread across different partitions.

Spark must bring together records with the same department key to calculate the correct count.

**Before grouping**

P0

IT, HR

P1

Sales, IT

P2

HR, Finance

P3

IT, Sales

**Shuffle**

Redistribute records by department key

**After grouping**

**IT**

Grouped records

**HR**

Grouped records

**Sales**

Grouped records

**Finance**

Grouped records

This normally involves a wide transformation and shuffle.

The output partition count can differ from the input partition count.

## **6.&#x20;**`repartition()`**&#x20;– changing partition count**

Suppose your DataFrame has 4 partitions.

You execute:

```python
df2 = df.repartition(8)
```

Now Spark requests 8 partitions.

```plaintext
Before:
P0  P1  P2  P3

       |
       v

     Shuffle

       |
       v

After:
P0 P1 P2 P3 P4 P5 P6 P7
```

Important points:

- It can increase or decrease the partition count.
- It normally performs a shuffle.
- It redistributes records.
- It does not guarantee perfectly equal partition sizes.

You can also use a column:

```python
df2 = df.repartition(8, "department")
```

This redistributes records based on the department key.

Rows with the same key go to the same partition under that partitioning scheme, but an uneven key distribution can cause skew.

## **7.&#x20;**`coalesce()`**&#x20;– reducing partitions**

Suppose you have 8 partitions.

```python
df2 = df.coalesce(2)
```

Default behaviour:

```plaintext
Before:
P0 P1 P2 P3 P4 P5 P6 P7

       |
       v

Combine existing partitions

       |
       v

After:
P0 P1
```

Unlike normal `repartition()`, default `coalesce()` avoids a full shuffle.

It is useful when you want to reduce the number of partitions, for example before writing a smaller output dataset.

But the resulting partitions may have uneven sizes.

## **8. What is shuffle, and why does it affect partitions?**

A shuffle means Spark redistributes records between partitions.

Consider this:

```python
df.groupBy("department").count()
```

Initially, the IT records may be spread across several partitions.

To aggregate by department, Spark redistributes data so records with the same key can be processed together.

This can involve:

1. Reading records from input partitions.
2. Creating intermediate aggregation data.
3. Writing shuffle output.
4. Reading shuffle output in a later stage.
5. Performing the final aggregation.

In Spark UI, look for:

- Shuffle Write
- Shuffle Read
- Exchange in the physical plan
- Additional stages

A shuffle is expensive compared with a simple row-level operation, because it may involve disk and network transfer.

## **9. What is&#x20;**`spark.sql.shuffle.partitions`**?**

This is an important configuration.

```python
spark.conf.get("spark.sql.shuffle.partitions")
```

It controls the default number of partitions for many SQL shuffle operations.

A common default is 200.

You can change it:

```python
spark.conf.set("spark.sql.shuffle.partitions", 8)
```

Now a grouping or join may initially use 8 shuffle partitions, depending on the physical plan and AQE.

Do not confuse this with:

```python
df.repartition(8)
```

The first is a Spark SQL configuration for many shuffle operations. The second explicitly requests repartitioning of a particular DataFrame.

## **10. What is AQE partition coalescing?**

Adaptive Query Execution (AQE) allows Spark to adjust parts of its execution plan using runtime statistics.

Imagine Spark initially plans 200 shuffle partitions.

After the shuffle, it discovers that the data is relatively small.

AQE may combine smaller shuffle partitions to avoid running many tiny tasks.

```plaintext
Initial shuffle partitions:
200

       |
       v

Spark observes actual data sizes

       |
       v

AQE combines small partitions

       |
       v

Fewer partitions for the next stage
```

This is why you may sometimes see fewer tasks than the initially configured shuffle partition count.

Check:

```python
spark.conf.get("spark.sql.adaptive.enabled")
```

## **11. What is data skew?**

Imagine 4 partitions:

| Partition | Records |
| --------- | ------- |
| P0        | 10,000  |
| P1        | 12,000  |
| P2        | 9,000   |
| P3        | 500,000 |

Partition 3 contains much more data.

The task processing P3 may take considerably longer than the others.

Even if three tasks finish quickly, the stage may need to wait for the slow task.

This is called **data skew**.

Look for:

- One task taking much longer than others.
- Large differences in shuffle read.
- Uneven task input sizes.
- A few tasks remaining active after most have completed.

Increasing partition count alone may not solve skew, especially if one key dominates the data.

## **12. How to inspect partitions in Spark UI**

When you run a DataFrame action, open the Spark UI.

| Spark UI section | What to observe                                                   |
| ---------------- | ----------------------------------------------------------------- |
| Jobs             | Which action submitted execution work?                            |
| Stages           | How many stages were created?                                     |
| Tasks            | How many tasks ran in each stage?                                 |
| Stage Details    | Task duration, shuffle read/write, input metrics.                 |
| SQL              | Physical plan and operators such as Exchange, Filter and Project. |
| Storage          | Number of cached partitions, if data is persisted.                |

A useful relationship:

```plaintext
Stage with 4 input partitions
          |
          v
Typically 4 tasks
          |
          v
Each task processes one partition
```

But after a shuffle, the next stage may have a different partition count.

## **13. Practical experiment for your laptop**

Try this small program with 100 records and 4 partitions. It will show you the actual distribution before and after filtering, repartitioning and coalescing.

```python

import os
import sys

os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

from pyspark.sql import SparkSession, types as T

spark = (
    SparkSession.builder
    .appName("Understanding_DataFrame_Partitions")
    .master("local[*]")
    .getOrCreate()
)

data = [
    (i, f"Employee_{i}", ["IT", "HR", "Sales", "Finance"][i % 4], 30000 + i * 500)
    for i in range(1, 101)
]

schema = T.StructType([
    T.StructField("emp_id", T.IntegerType(), False),
    T.StructField("name", T.StringType(), False),
    T.StructField("department", T.StringType(), False),
    T.StructField("salary", T.IntegerType(), False)
])

rdd = spark.sparkContext.parallelize(data, 4)
df = spark.createDataFrame(rdd, schema)


def inspect_partitions(dataframe, title):
    print(f"\n--- {title} ---")
    print("Number of partitions:", dataframe.rdd.getNumPartitions())

    def inspect(index, rows):
        records = list(rows)
        yield (index, len(records), records[:3])

    # One action to inspect all partitions
    details = (
        dataframe.rdd
        .mapPartitionsWithIndex(inspect)
        .collect()
    )

    for partition_id, count, sample in details:
        print(f"Partition {partition_id}: {count} rows")
        print("Sample:", sample)


# Original DataFrame
inspect_partitions(df, "ORIGINAL")

# Filter transformation
filtered = df.filter(df.salary > 50000)
inspect_partitions(filtered, "AFTER FILTER")

# Repartition transformation
repartitioned = df.repartition(8)
inspect_partitions(repartitioned, "AFTER REPARTITION")

# Coalesce transformation
coalesced = repartitioned.coalesce(2)
inspect_partitions(coalesced, "AFTER COALESCE")

print("\n--- REPARTITION EXECUTION PLAN ---")
repartitioned.explain("formatted")

print("\nSpark UI:", spark.sparkContext.uiWebUrl)

input("\nPress ENTER to stop Spark...")
spark.stop()

```

## **14. What should you observe?**

| Experiment           | Expected partitions |
| -------------------- | ------------------- |
| Original DataFrame   | 4                   |
| After filter         | 4                   |
| After repartition(8) | 8                   |
| After coalesce(2)    | 2                   |

The partition inspection uses one `collect()` action for each DataFrame. Therefore, you should expect four action submissions in the usual case.

Notice:

- Filter changes the number of records, not normally the number of partitions.
- Repartition redistributes records and normally causes a shuffle.
- Coalesce reduces partitions without a full shuffle by default.



## **Final understanding**

Remember these five points:

1. **Partition = data chunk.**
2. **Task = work performed on a partition.**
3. **CPU core = resource that executes tasks.**
4. **Shuffle = redistribution of data between partitions.**
5. **Partition count can change during execution**, especially around shuffles and AQE.

When you understand these relationships, reading the Spark UI becomes much easier.