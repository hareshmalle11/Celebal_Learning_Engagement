# **PySpark Shuffle – Understand What Actually Happens to Your Data**





1. Where the data is before a shuffle.
2. Why Spark needs to move it.
3. How Spark decides where each record should go.
4. How records travel from one task to another.
5. How the receiving tasks collect the correct records.
6. What you can see at every step in Spark UI.
.

## **1. First, understand the problem shuffle solves**

Imagine you have 12 employee records distributed across 3 partitions.

Each employee belongs to one department: IT, HR or Sales.

**Before shuffle – original data**

**Partition 0**

Ravi – IT

Priya – HR

Arjun – IT

Meena – Sales

**Partition 1**

Kiran – HR

Sneha – IT

Rahul – Sales

Pooja – HR

**Partition 2**

Varun – Sales

Divya – IT

Teja – HR

Anu – Sales

The same department is spread across different partitions.

Now suppose you execute:

```python
df.groupBy("department").count()
```

You want this result:

| Department | Count |
| ---------- | ----- |
| IT         | 4     |
| HR         | 4     |
| Sales      | 4     |

Here's the problem:

- Partition 0 has IT, HR and Sales.
- Partition 1 has IT, HR and Sales.
- Partition 2 has IT, HR and Sales.

If each task counts only its own partition, it can calculate only a partial count.

For example:

| Partition | IT    | HR    | Sales |
| --------- | ----- | ----- | ----- |
| P0        | 2     | 1     | 1     |
| P1        | 1     | 2     | 1     |
| P2        | 1     | 1     | 2     |
| **Total** | **4** | **4** | **4** |

Spark needs to combine the information belonging to the same department.

**This is why Spark needs shuffle: to redistribute data so records with the same grouping key can be processed together.**

## **2. Does Spark collect all data into one place first?**

No. This is the most important point.

**Shuffle does not mean Spark collects all records into the driver first.**

Instead, Spark distributes the work across tasks.

Think of it as two groups of tasks:

- **Map-side tasks:** Read the original partitions, process records and prepare shuffle data.
- **Reduce-side tasks:** Fetch the relevant shuffle data from all map-side tasks and process it.

The word *reduce* here refers to the receiving side of the shuffle. It does not mean every operation must use the RDD `reduce()` function.

## **3. How does Spark decide where each record goes?**

Let's say Spark has 3 output partitions for the grouping operation.

It uses the grouping key, `department`, to determine the destination partition.

Conceptually:

```plaintext
Record: Ravi, IT
         |
         v
Use department = IT
         |
         v
Calculate hash of IT
         |
         v
Choose destination partition
```

The same department key is assigned to the same destination partition.

For example, imagine Spark makes this assignment:

| Department | Destination |
| ---------- | ----------- |
| IT         | Partition 0 |
| HR         | Partition 1 |
| Sales      | Partition 2 |

This is an illustration, not a guaranteed mapping of IT, HR and Sales in your actual Spark execution.

The important rule is:

**Records with the same grouping key must reach the same destination partition for the final grouping operation.**

## **4. Now follow the actual data movement**

We have 3 original partitions and 3 destination partitions.

For the moment, imagine each original partition has three records:

**Step 1 – Original partitions**

**P0**

IT

HR

IT

**P1**

HR

Sales

IT

**P2**

Sales

HR

Sales

**Step 2 – Each task separates data by destination**

Each task creates shuffle output for the different destination partitions.

**Task 0**

IT → P0

HR → P1

**Task 1**

IT → P0

HR → P1

Sales → P2

**Task 2**

HR → P1

Sales → P2

**Step 3 – Shuffle output is fetched by destination**

**P0**

All IT data

**P1**

All HR data

**P2**

All Sales data

The receiving tasks fetch their respective shuffle data from the output of all relevant upstream tasks.

Notice something:

- Task 0 has some IT and HR data.
- Task 1 has IT, HR and Sales data.
- Task 2 has HR and Sales data.

The receiving task for IT needs data from Task 0, Task 1 and Task 2 wherever those tasks produced IT output.

It does not need the entire contents of every original partition. It fetches only the shuffle data belonging to its destination.

## **5. The most important part: how tasks communicate**

Let's look at the internal process more closely.

Suppose Task 0 processes Partition 0.

It produces shuffle output for three destinations:

```plaintext
Task 0
  |
  +---- Output for destination P0
  |
  +---- Output for destination P1
  |
  +---- Output for destination P2
```

Task 1 does the same thing.

Task 2 does the same thing.

Conceptually, Spark creates a matrix of shuffle output:

| Map-side task | Destination P0 | Destination P1 | Destination P2 |
| ------------- | -------------- | -------------- | -------------- |
| Task 0        | IT data        | HR data        | Empty          |
| Task 1        | IT data        | HR data        | Sales data     |
| Task 2        | Empty          | HR data        | Sales data     |

This is the key to understanding shuffle.

Each map-side task produces data for multiple destination partitions. The receiving task fetches its portion from all the map-side tasks.

For example:

```plaintext
Receiving Task for P0
       |
       +---- Fetch P0 output from Task 0
       |
       +---- Fetch P0 output from Task 1
       |
       +---- Fetch P0 output from Task 2
       |
       v
     Process IT
```

In a cluster:

- The shuffle output is stored by the upstream executors.
- The downstream tasks fetch the required shuffle blocks.
- Data may travel across machines over the network.
- Shuffle data is commonly written to local disk and fetched from there, with memory and other optimizations also involved.

In your `local[*]` setup, Spark runs locally in one JVM, so you won't see real communication between separate machines. Shuffle files and fetch operations still happen, but locally.

**One correction to remember:** Spark does not simply wait for every original record to arrive at one central location. It produces distributed shuffle output, and receiving tasks fetch only the portions assigned to them.

## **6. One more important detail: Spark often combines data before shuffle**

For your `groupBy("department").count()` example, Spark can perform partial aggregation before sending data across the shuffle.

Suppose Partition 0 contains:

```plaintext
IT
IT
HR
Sales
IT
```

Instead of sending all five records, Spark can calculate:

```plaintext
IT     → 3
HR     → 1
Sales  → 1
```

It can shuffle these partial results.

The receiving task then adds the partial counts from all the original partitions.

This is called **partial aggregation** or **map-side aggregation**.

That's why the number of records written to shuffle may be smaller than the original number of records.

It also explains why a groupBy shuffle may not move every original row.

This optimization applies to suitable aggregations. Not every shuffle operation can reduce its data this way. For example, some joins must shuffle actual rows.

# **7. Let's perform the shuffle ourselves**

Now we'll create a small experiment where you can follow the shuffle in Spark UI.

We'll deliberately use:

- 12 employee records.
- 3 original partitions.
- 3 shuffle partitions.
- One `groupBy()` operation.
- One action to execute it.

We'll also disable AQE temporarily so Spark doesn't dynamically change the shuffle partition count. This makes the first experiment easier to understand.

### **Complete runnable code**

```python

import os
import sys

os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

from pyspark.sql import SparkSession, types as T

spark = (
    SparkSession.builder
    .appName("Understanding_Shuffle")
    .master("local[*]")
    .config("spark.sql.shuffle.partitions", "3")
    .config("spark.sql.adaptive.enabled", "false")
    .getOrCreate()
)

spark.sparkContext.setLogLevel("ERROR")

# 12 records
data = [
    (1, "Ravi", "IT"),
    (2, "Priya", "HR"),
    (3, "Arjun", "IT"),
    (4, "Meena", "Sales"),

    (5, "Kiran", "HR"),
    (6, "Sneha", "IT"),
    (7, "Rahul", "Sales"),
    (8, "Pooja", "HR"),

    (9, "Varun", "Sales"),
    (10, "Divya", "IT"),
    (11, "Teja", "HR"),
    (12, "Anu", "Sales")
]

schema = T.StructType([
    T.StructField("id", T.IntegerType(), False),
    T.StructField("name", T.StringType(), False),
    T.StructField("department", T.StringType(), False)
])

# Create exactly 3 input partitions
rdd = spark.sparkContext.parallelize(data, 3)
df = spark.createDataFrame(rdd, schema)

print("Original partitions:", df.rdd.getNumPartitions())

# Group records by department
result = df.groupBy("department").count()

# Inspect the physical execution plan BEFORE executing
print("\n========== PHYSICAL PLAN ==========")
result.explain("formatted")

# This action executes the grouping and collects
# only the final 3 aggregate rows to the driver.
print("\n========== FINAL RESULT ==========")
print(result.collect())

print("\nSpark UI:", spark.sparkContext.uiWebUrl)

input("\nInspect Spark UI, then press ENTER to stop...")
spark.stop()

```

## **8. What exactly should you inspect in Spark UI?**

Run the program and open the Spark UI.

### **First: SQL tab**

Find the SQL execution for your groupBy operation.

Look for these operators in the physical plan:

| Operator         | Meaning                     |
| ---------------- | --------------------------- |
| Scan ExistingRDD | Reads your original records |
| HashAggregate    | Performs aggregation        |
| Exchange         | Shuffle boundary            |
| HashAggregate    | Performs final aggregation  |

A simplified physical plan looks like this:

```plaintext
Final HashAggregate
        |
        v
Exchange
(hashpartitioning department, 3)
        |
        v
Partial HashAggregate
        |
        v
Scan ExistingRDD
```

Read it from bottom to top:

1. Read the original data.
2. Perform partial aggregation inside the input partitions.
3. Exchange the partial results between partitions.
4. Perform the final aggregation.

**The&#x20;**`Exchange`**&#x20;operator is the most important thing to identify.** It indicates a shuffle exchange in this execution plan.

### **Second: Stages tab**

For this experiment, with AQE disabled, you should generally see two stages associated with the shuffle:

| Stage   | Expected tasks | What happens                                            |
| ------- | -------------- | ------------------------------------------------------- |
| Stage 0 | 3              | Read original partitions and produce partial aggregates |
| Stage 1 | 3              | Fetch shuffled data and perform final aggregation       |

The task counts correspond to the input and shuffle partitions in this experiment. Other implementation details can introduce additional execution activity.

### **Third: Open Stage 0**

Look for:

- Number of tasks: 3.
- Shuffle Write Size.
- Shuffle Write Records.
- Task duration.

An interesting observation:

Your original data has 12 records, but partial aggregation can reduce the records sent into the shuffle.

Each input partition has all three departments. It can therefore produce three partial aggregation records.

So, in this example, you can expect approximately:

# **12**

Original records

# **9**

Partial aggregation records sent to shuffle

Three partial records from each of three input partitions, assuming the expected aggregation plan.

Check the actual Shuffle Write Records metric rather than assuming it.

### **Fourth: Open Stage 1**

Look for:

- Number of tasks: 3.
- Shuffle Read Size.
- Shuffle Read Records.
- Task duration.

This is where receiving tasks fetch the shuffle output and calculate the final results.

Your final output should be:

```plaintext
IT       4
HR       4
Sales    4
```

The order of rows may differ.

## **9. Important distinction: Shuffle vs collect()**

There are two different things happening in our program.

```python
result = df.groupBy("department").count()
```

This builds a DataFrame execution plan. It does not immediately perform the shuffle.

```python
result.collect()
```

This triggers execution. Spark performs the shuffle, completes the aggregation, and then returns the final result rows to the Python driver.

So:

- **Shuffle:** Moves intermediate data between Spark tasks.
- **collect():** Returns the final DataFrame rows to the driver.

They are not the same operation.

## **10. The complete mental picture**

Keep this flow in your mind:

```plaintext
             ORIGINAL DATA
                   |
          3 input partitions
                   |
          3 map-side tasks
                   |
          Partial aggregation
                   |
          Shuffle output created
                   |
       +-----------+-----------+
       |           |           |
       v           v           v
   Destination  Destination  Destination
       P0          P1          P2
       |           |           |
       +-----------+-----------+
                   |
             Shuffle fetch
                   |
          3 receiving tasks
                   |
           Final aggregation
                   |
             Final result
                   |
              Driver
```

**One thing I want you to remember:** Spark does not gather all the original data into one place and then distribute it again. The upstream tasks independently produce shuffle output, and downstream tasks fetch the portions they need.
