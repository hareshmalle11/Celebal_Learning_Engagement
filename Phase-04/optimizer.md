# **Partitions, Shuffles, and Why Shuffles Are Expensive in Apache Spark**

These three concepts are closely connected. To understand how Spark distributes data across executors, how it processes data in parallel, and why some Spark operations take more time than others, you need to understand partitions and shuffles.

The central idea is:

- **Partition:** A smaller logical division of a distributed dataset.
- **Partitioning:** The way Spark distributes records across those partitions.
- **Shuffle:** The process of redistributing data between partitions, often across executors.
- **Shuffle cost:** The additional network communication, serialization, disk operations, and computation required to redistribute data.

Let's understand each concept in detail.

## **1. What is a Partition in Spark?**

A Partition is a logical division of a large dataset into smaller pieces.

Spark uses partitions to distribute data processing across multiple executors.

Imagine you have an e-commerce dataset containing 1 million order records.

If Spark kept all 1 million records as one single partition, processing would have limited parallelism.

Instead, Spark divides the dataset into multiple partitions.

For example, assume it creates 4 partitions:

```
                E-commerce Dataset
                  1 Million Rows
                         |
                  Spark Partitions
                         |
          +--------------+--------------+
          |              |              |
       Partition 1    Partition 2    Partition 3    Partition 4
       250K rows      250K rows      250K rows      250K rows
          |              |              |              |
       Executor 1     Executor 2     Executor 3     Executor 4
          |              |              |              |
       Process        Process        Process        Process
       250K rows      250K rows      250K rows      250K rows
```

Each partition can be processed independently when the operation does not require data from other partitions.

This is how Spark achieves parallel processing.

### **Why does Spark divide data into partitions?**

There are several reasons.

**1. Parallel processing**

Suppose you have 4 partitions and 4 available task slots.

Spark can process all 4 partitions simultaneously.

Without partitioning, Spark would have much less opportunity to distribute the workload.

**2. Distributing workload across executors**

Executors are separate processes that run on worker machines.

Spark schedules tasks to executors, and those tasks process partitions.

**3. Managing large datasets**

A large dataset can be processed as smaller pieces instead of requiring the entire dataset to be processed by one task.

**4. Fault recovery**

If an executor fails while processing a partition, Spark can reschedule the affected task and reconstruct lost intermediate data when necessary.

## **2. Partition, Task, and Executor — What is the difference?**

These three terms are related, but they do not mean the same thing.

| Concept   | Meaning                                                          |
| --------- | ---------------------------------------------------------------- |
| Partition | A logical division of a dataset                                  |
| Task      | A unit of work that processes a partition for a particular stage |
| Executor  | A process that runs tasks                                        |

Consider:

```
              Dataset
                 |
          8 Partitions
                 |
            Spark Job
                 |
             Stage 1
                 |
            8 Tasks
                 |
       +---------+---------+
       |         |         |
    Executor 1 Executor 2 Executor 3
       |         |         |
     Tasks     Tasks     Tasks
```

Suppose:

- Partitions = 8
- Executors = 4
- Available cores per executor = 2

Total available task slots:

\\[ 4 \times 2 = 8 \\]

Therefore, up to 8 tasks can execute concurrently under these assumptions.

Since there are 8 partitions, all 8 tasks can potentially run together.

Now suppose you have 20 partitions.

```
Total Partitions = 20
Available Task Slots = 8

First execution:
8 tasks

Second execution:
8 tasks

Third execution:
4 tasks
```

The total number of tasks is still 20. Spark simply processes them in multiple waves.

**Important:** A partition is data; a task is the work performed on that data. The executor is the process that performs the work.

## **3. How does Spark create Partitions?**

Spark can obtain partitions in several ways, depending on where the data comes from.

### **A. Reading data from files**

Suppose you have a Parquet dataset stored in a distributed file system or cloud storage.

```
df = spark.read.parquet("sales/")
```

Spark examines the files and their sizes, file layout, and read configuration to determine how to create input partitions.

For example:

```
             sales/
               |
       +-------+-------+
       |       |       |
     file1   file2   file3
       |       |       |
       +-------+-------+
               |
       Spark Input Partitions
               |
       P1   P2   P3   P4   P5
```

A common misunderstanding is that one file always equals one Spark partition.

That is not necessarily true.

- A large file can be divided into multiple input partitions.
- Multiple small files can sometimes be grouped into one input partition.
- File formats, file sizes, and Spark configurations influence partition creation.

Therefore, the number of input files and the number of Spark partitions are not necessarily equal.

### **B. Creating DataFrames from local data**

```
data = [    (1, "Ravi"),    (2, "Kumar"),    (3, "Arjun"),    (4, "Sai")]df = spark.createDataFrame(data, ["id", "name"])
```

Spark distributes this data into partitions according to the creation method and execution environment.

### **C. Explicitly creating partitions**

You can control the number of partitions using operations such as:

```
df.repartition(4)
```

This creates a DataFrame with 4 partitions, subject to the operation's execution and partitioning semantics.

You can inspect the number of partitions:

```
df.rdd.getNumPartitions()
```

Example:

```
df = spark.read.parquet("sales/")print(df.rdd.getNumPartitions())
```

Output might be:

```
8
```

This means the DataFrame currently has 8 RDD partitions.

The exact number depends on the dataset and Spark's execution decisions.

## **4. What happens when the number of partitions is too small or too large?**

Partition count has a direct effect on parallelism and execution overhead.

### **A. Too few partitions**

Suppose:

- Dataset size = 100 GB
- Partitions = 2

```
             100 GB Dataset
                    |
              2 Partitions
                    |
            +-------+-------+
            |               |
          50 GB           50 GB
            |               |
          Task 1          Task 2
```

Only two tasks can process this stage at a time.

Even if the cluster has 20 available task slots, 18 of them may remain unused for this stage.

Possible problems:

- Poor cluster utilization.
- Limited parallelism.
- Large amounts of data per task.
- Increased memory pressure per task.
- Longer-running tasks.

### **B. Too many partitions**

Suppose:

- Dataset size = 100 MB
- Partitions = 10,000

Each partition contains very little data on average.

```
              100 MB Dataset
                     |
                10,000 Partitions
                     |
                10,000 Tasks
```

Spark now has to schedule and manage thousands of very small tasks.

Possible problems:

- Task scheduling overhead.
- Excessive task management.
- More metadata and bookkeeping.
- Too many small output files if writing one file per output partition.
- Poor overall efficiency.

### **C. Balanced partitioning**

A suitable number of partitions provides enough parallelism without creating excessive scheduling overhead.

The ideal number depends on:

- Dataset size.
- Available executor cores.
- Data distribution.
- Type of transformation.
- Shuffle volume.
- Memory available.
- File format and storage system.

There is no single partition count that is best for every workload.

## **5. What is a Shuffle in Spark?**

A Shuffle is the process of redistributing data between partitions so that records required for the same operation can be brought together.

This is one of the most important concepts in Spark architecture.

Let's understand it with an example.

Suppose you have employee records:

| Employee | Department | Salary |
| -------- | ---------- | ------ |
| Ravi     | IT         | 40000  |
| Kumar    | HR         | 30000  |
| Arjun    | IT         | 60000  |
| Sai      | HR         | 35000  |
| Ramesh   | IT         | 50000  |
| Manoj    | Finance    | 45000  |

Assume Spark distributes these records into three partitions.

```
Partition 1          Partition 2          Partition 3

Ravi - IT            Kumar - HR            Arjun - IT
Sai - HR             Ramesh - IT           Manoj - Finance
```

Now you execute:

```
result = df.groupBy("department").sum("salary")
```

Your requirement is:

| Department | Total Salary |
| ---------- | ------------ |
| IT         | 150000       |
| HR         | 65000        |
| Finance    | 45000        |

But there is a problem.

The IT records are spread across multiple partitions. The HR records are also spread across multiple partitions.

Spark needs to bring records belonging to the same department together so it can calculate their total salary.

This is where Shuffle happens.

### **How does Shuffle work?**

Conceptually, Spark performs the following steps:

**Step 1: Read records from existing partitions.**

```
Partition 1          Partition 2          Partition 3

Ravi - IT            Kumar - HR            Arjun - IT
Sai - HR             Ramesh - IT           Manoj - Finance
```

**Step 2: Determine where each record should go.**

Spark uses a partitioning strategy to determine the destination partition.

For a typical hash-based aggregation, it can use the grouping key, such as department, to determine the destination.

Conceptually:

```
Department = IT       → Destination Partition 1
Department = HR       → Destination Partition 2
Department = Finance  → Destination Partition 3
```

**Step 3: Redistribute records.**

```
Original Partitions
       |          |          |
       +----------+----------+
                  |
                Shuffle
                  |
        +---------+---------+
        |         |         |
       IT        HR      Finance
        |         |         |
     Partition 1 Partition 2 Partition 3
```

**Step 4: Aggregate the records.**

```
Partition 1          Partition 2          Partition 3

IT records           HR records           Finance records
     |                    |                    |
  Calculate            Calculate            Calculate
    Sum                  Sum                  Sum
     |                    |                    |
  150000                65000                45000
```

Now the records required for each aggregation have been brought together.

This redistribution is called a Shuffle.

## **6. What exactly happens internally during a Shuffle?**

Let's go deeper into what Spark executors actually do.

A shuffle generally involves two major sides:

1. Shuffle Map Side (Shuffle Write)
2. Shuffle Reduce Side (Shuffle Read)

### **A. Shuffle Map Side — Shuffle Write**

The executors processing the earlier stage prepare intermediate data for redistribution.

Consider:

```
Executor 1          Executor 2          Executor 3

Partition 1        Partition 2         Partition 3
    |                  |                   |
    +------------------+-------------------+
                       |
              Determine destination
                 partition for
                  each record
                       |
                Shuffle Write
                       |
             Intermediate shuffle data
```

The data is organized into output buckets corresponding to destination partitions.

Depending on the operation and execution implementation, Spark may:

- Serialize records.
- Organize records by destination partition.
- Sort or aggregate records where required.
- Buffer intermediate data.
- Write shuffle data to local disk.
- Record metadata needed to retrieve that data.

This is called shuffle write.

### **B. Shuffle Reduce Side — Shuffle Read**

The next stage needs the redistributed records.

Executors fetch the required shuffle blocks from the executors that produced them.

```
        Shuffle Data Produced by Previous Stage

       Executor 1      Executor 2      Executor 3
           |               |               |
           +---------------+---------------+
                           |
                      Shuffle Read
                           |
                +----------+----------+
                |          |          |
           Destination  Destination Destination
           Partition 1   Partition 2  Partition 3
                |          |          |
             IT Data    HR Data    Finance Data
```

The receiving executors read the required blocks, deserialize records, and perform the next computation.

The data may need to travel over the network, especially when the destination partition is on another executor.

This is called shuffle read.

**Important:** A shuffle is not simply moving all data from one machine to another. It is redistributing records from multiple source partitions into destination partitions according to the requirements of the next operation.

## **7. Why are Shuffles expensive?**

This is the most important question.

Spark is designed to process distributed data efficiently. However, when data needs to be redistributed, several additional operations become necessary.

There are five major reasons.

### **1. Network communication**

Suppose Executor 1 has some IT records, but those records need to be processed by an executor responsible for a different destination partition.

The records must be transferred over the network.

```
Executor 1  ───────────────> Executor 3
Executor 2  ───────────────> Executor 1
Executor 3  ───────────────> Executor 2
```

When a dataset is large, this network transfer can involve gigabytes of data.

Network communication is generally slower than processing data already available in local memory.

More network transfer means more time spent waiting for data.

### **2. Disk I/O**

Shuffle data often needs to be written to disk and subsequently read.

For example:

```
Original Data
     |
Prepare Shuffle Data
     |
Write Intermediate Data to Disk
     |
Read Shuffle Data
     |
Continue Processing
```

Why does Spark use disk?

Because shuffle data can be large, and it may not be practical to keep all intermediate data in memory.

Disk operations introduce additional latency and I/O overhead.

Spark can buffer and process some shuffle data in memory, but disk is commonly involved.

### **3. Serialization and Deserialization**

Data is often transferred between processes.

To move data efficiently, Spark needs to convert records into a transferable representation.

This is called serialization.

At the receiving side, Spark converts the representation back into usable records.

This is called deserialization.

```
Executor 1
    |
Original Objects
    |
Serialization
    |
Bytes / Encoded Data
    |
Network Transfer
    |
Deserialization
    |
Executor 2
    |
Usable Records
```

Both operations consume CPU resources.

When millions of records are involved, the overhead can become significant.

### **4. Sorting and Aggregation**

Some shuffle operations require records to be grouped, sorted, or aggregated.

For example:

```
df.groupBy("department").sum("salary")
```

Spark needs to combine records belonging to the same department.

Depending on the physical execution plan, Spark may perform partial aggregation before the shuffle and final aggregation after it.

Other operations, such as sorting, require additional ordering work.

These operations consume CPU and memory.

### **5. Stage dependency and waiting**

A shuffle introduces a dependency between stages.

For example:

```
             STAGE 1
                |
          Shuffle Write
                |
          Shuffle Data
                |
          STAGE 2
                |
          Shuffle Read
                |
          Continue Work
```

The downstream stage needs the required shuffle output from the previous stage.

Spark cannot simply ignore that dependency and execute the downstream work immediately.

This creates coordination and waiting overhead.

### **Putting the costs together**

**Why shuffle is expensive**

1. **Network transfer**

   Data moves between executors.
2. **Disk I/O**

   Intermediate data may be written and read from disk.
3. **Serialization and deserialization**

   Records are encoded and decoded.
4. **CPU and memory work**

   Data may need sorting, grouping, aggregation, and buffering.
5. **Stage coordination**

   Downstream work depends on shuffle output becoming available.

This is why Spark developers generally try to avoid unnecessary shuffles.

## **8. Which Spark operations cause Shuffle?**

Not every transformation causes a shuffle.

This distinction is important.

### **Operations that generally do not require a shuffle**

These are typically narrow transformations:

| Operation      | Explanation                                    |
| -------------- | ---------------------------------------------- |
| `filter()`     | Filters records within existing partitions     |
| `map()`        | Processes individual records                   |
| `flatMap()`    | Produces records from individual input records |
| `select()`     | Selects columns                                |
| `withColumn()` | Adds or transforms a column in common cases    |

Example:

```
result = (    df.filter(df.salary > 30000)      .select("name", "salary"))
```

These operations can generally be processed locally within their existing partitions.

### **Operations that commonly cause Shuffle**

| Operation       | Why shuffle is required                                                                 |
| --------------- | --------------------------------------------------------------------------------------- |
| `groupBy()`     | Records with the same grouping key need to be brought together                          |
| `distinct()`    | Duplicate records must be identified across partitions                                  |
| `repartition()` | Data is redistributed into a new partitioning                                           |
| `orderBy()`     | Global sorting requires data redistribution in typical distributed execution            |
| Many joins      | Matching records must be brought together unless a strategy such as broadcast avoids it |
| `reduceByKey()` | Values with the same key must be combined across partitions                             |

Remember that these are common execution patterns. The actual physical plan can differ depending on Spark optimizations and the input's existing partitioning.

## **9. How to reduce Shuffle in Spark**

Completely eliminating shuffle is not possible because some operations genuinely require data redistribution.

However, unnecessary shuffle can be reduced.

### **A. Filter data before a shuffle**

Suppose you have 100 million sales records.

You only need completed orders.

Consider this:

```
result = (    df.groupBy("customer_id")      .sum("amount")      .filter("sum(amount) > 10000"))
```

Compare it with:

```
filtered = df.filter(df.status == "Completed")result = (    filtered.groupBy("customer_id")            .sum("amount")            .filter("sum(amount) > 10000"))
```

The second approach filters completed orders before the grouping shuffle.

This can reduce the amount of data that needs to be redistributed.

However, the filter on the aggregated total must remain after the aggregation because it depends on the calculated result.

### **B. Use Broadcast Join when appropriate**

Suppose you have:

- Orders table: 100 GB.
- Country lookup table: 5 MB.

You want to join them using `country_id`.

A normal shuffle-based join might redistribute data from both sides.

But the country lookup table is small.

Spark can send a copy of the small table to each executor using a Broadcast Join.

```
            Small Country Table
                   |
                Broadcast
                   |
       +-----------+-----------+
       |           |           |
   Executor 1  Executor 2  Executor 3
       |           |           |
   Orders Data Orders Data Orders Data
       |           |           |
       +-----------+-----------+
                   |
              Local Join
```

PySpark example:

```
from pyspark.sql.functions import broadcastresult = orders.join(    broadcast(countries),    on="country_id",    how="inner")
```

This can avoid shuffling the large orders dataset.

However, broadcasting a table that is too large can create memory problems on executors.

### **C. Avoid unnecessary repartitioning**

Consider:

```
df = df.repartition(20)df = df.repartition(40)df = df.repartition(60)
```

Each `repartition()` can introduce another shuffle.

Repeatedly changing partition counts without a real requirement creates unnecessary work.

Use repartitioning when there is a reason, such as improving parallelism or preparing data for a later operation.

### **D. Use&#x20;**`reduceByKey()`**&#x20;instead of&#x20;**`groupByKey()`**&#x20;when applicable to RDDs**

This is an important optimization in RDD processing.

Suppose you have:

```
Partition 1:
(IT, 100)
(IT, 200)

Partition 2:
(IT, 300)
(HR, 400)
```

You want to calculate the sum for each key.

**Using groupByKey():**

Spark transfers all values for the same key and groups them.

```
IT → [100, 200, 300]
HR → [400]
```

Then it calculates the sums.

**Using reduceByKey():**

Spark can perform local aggregation before the shuffle.

Partition 1:

```
IT → 300
```

Partition 2:

```
IT → 300
HR → 400
```

Now it shuffles these partial results:

```
IT → 300 + 300 = 600
HR → 400
```

Instead of transferring every original value, it can transfer fewer partially aggregated values.

Example:

```
result = rdd.reduceByKey(lambda a, b: a + b)
```

This is known as **Map-Side Combine** or local aggregation before shuffle.

It can significantly reduce shuffle data for suitable operations.

### **E. Use appropriate partition counts**

Too few partitions can create large tasks, while too many can create excessive overhead.

For shuffle operations, the number of destination partitions also affects the amount of work.

For DataFrames, you can inspect and configure shuffle partitioning.

```
spark.conf.get("spark.sql.shuffle.partitions")
```

You can set it:

```
spark.conf.set("spark.sql.shuffle.partitions", "100")
```

This setting controls the default number of shuffle partitions for many Spark SQL operations.

It is not the same as the number of input partitions.

Also, Adaptive Query Execution can coalesce shuffle partitions at runtime when enabled.

## **10.&#x20;**`repartition()`**&#x20;vs&#x20;**`coalesce()`**&#x20;— Important distinction**

Both operations can change the number of partitions, but they work differently.

### **A. repartition()**

`repartition()` redistributes data and generally performs a full shuffle.

Example:

```
df = df.repartition(8)
```

Suppose the DataFrame originally has 4 partitions.

```
Before:

P1    P2    P3    P4

        |
      Shuffle
        |

After:

P1'   P2'   P3'   P4'   P5'   P6'   P7'   P8'
```

Records are redistributed across the new partitions.

You can also repartition using a column:

```
df = df.repartition(8, "customer_id")
```

This distributes records according to the partitioning expression. Records with the same partitioning key are assigned to the same hash partition.

This can help prepare data for certain operations.

### **B. coalesce()**

`coalesce()` is commonly used to reduce the number of partitions without a full shuffle.

Example:

```
df = df.coalesce(2)
```

Suppose the DataFrame has 8 partitions.

```
Before:

P1   P2   P3   P4   P5   P6   P7   P8

              |
           Coalesce
              |

After:

P1'        P2'
```

Spark combines existing partitions into fewer partitions, typically by creating dependencies on multiple existing partitions.

It generally avoids the full redistribution performed by `repartition()`.

### **Comparison**

| Feature               | repartition()                                           | coalesce()                           |
| --------------------- | ------------------------------------------------------- | ------------------------------------ |
| Shuffle               | Generally yes                                           | Generally no                         |
| Increasing partitions | Yes                                                     | Not normally useful for increasing   |
| Decreasing partitions | Yes                                                     | Yes                                  |
| Data redistribution   | Full redistribution                                     | Usually combines existing partitions |
| Cost                  | Generally higher                                        | Generally lower                      |
| Typical use           | Redistributing data or increasing/decreasing partitions | Reducing partitions efficiently      |

One important point: `coalesce()` without shuffle may create uneven partition sizes. It does not guarantee balanced data.

## **11. Data Skew — A major problem during Shuffle**

Data Skew occurs when data is distributed unevenly across partitions.

This can cause some tasks to process significantly more data than others.

Consider a customer dataset:

| Customer       | Records  |
| -------------- | -------- |
| Customer A     | 1,000    |
| Customer B     | 2,000    |
| Customer C     | 3,000    |
| Unknown / NULL | 5,00,000 |

Suppose you group by customer.

```
df.groupBy("customer").count()
```

If the same key appears very frequently, a large amount of data can be directed to one partition.

Conceptually:

```
          Shuffle Distribution

Partition 1       Partition 2       Partition 3
  2,000 rows        3,000 rows        5,00,000 rows
```

Now consider the task execution:

```
Task 1             Task 2             Task 3
  Fast               Fast               Very Slow
   |                  |                    |
   +------------------+--------------------+
                      |
              Stage waits for
              remaining work
```

Even though two tasks finish quickly, the stage cannot complete until the slow task finishes.

This is called a straggler problem when a task takes much longer than its peers. Data skew is one common reason.

### **Why does data skew happen?**

- One key occurs much more frequently than others.
- Many records contain NULL or a common default value.
- A join key has highly uneven frequency.
- The partitioning strategy distributes records unevenly.

### **How can Spark handle data skew?**

Some approaches include:

1. Salting keys to distribute heavily repeated keys across multiple partitions.
2. Filtering or separately processing extremely frequent keys when appropriate.
3. Increasing or adjusting partitioning where useful.
4. Using Adaptive Query Execution's skew join optimization.
5. Choosing a broadcast join when one side is sufficiently small.

AQE can split certain skewed shuffle partitions for supported join operations, allowing their work to be processed by multiple tasks.

## **12. How to identify Shuffle in Spark?**

There are two particularly useful places to inspect.

### **A.&#x20;**`explain()`**&#x20;— Physical execution plan**

Consider:

```
result = (    df.filter(df.amount > 500)      .groupBy("city")      .sum("amount"))result.explain("formatted")
```

Look for an operator named:

```
Exchange
```

For example, a simplified plan might look like:

```
HashAggregate
    |
Exchange
    |
HashAggregate
    |
Filter
    |
Scan parquet
```

Here, `Exchange` indicates a data redistribution operation, commonly a shuffle.

You may see other operators such as:

- `Exchange hashpartitioning(...)`
- `Exchange rangepartitioning(...)`
- `Sort`
- `HashAggregate`
- `BroadcastExchange`

The physical plan helps identify how Spark intends to execute the query.

### **B. Spark Web UI — Actual Shuffle statistics**

The Spark UI gives runtime information.



Open:

1. Spark Web UI.
2. Jobs.
3. Select the relevant job.
4. Open the associated stage.
5. Inspect the stage and task metrics.

Important metrics include:

| Metric                | Meaning                                         |
| --------------------- | ----------------------------------------------- |
| Shuffle Write Size    | Amount of intermediate data written for shuffle |
| Shuffle Write Records | Number of records written                       |
| Shuffle Read Size     | Amount of shuffle data read                     |
| Shuffle Read Records  | Number of records read                          |
| Fetch Wait Time       | Time spent waiting to fetch shuffle blocks      |
| Disk Spill            | Data spilled to disk during execution           |
| Memory Spill          | Intermediate data spilled from memory           |

**Example:**

Suppose a stage shows:

```
Shuffle Write: 5 GB
Shuffle Read: 5 GB
Disk Spill: 2 GB
Fetch Wait Time: High
```

This suggests that a significant amount of intermediate data is being redistributed, and the stage is experiencing additional disk and network-related overhead.

The metrics help identify where the time is going instead of assuming that every slow query has the same cause.

## **13. Complete example: Follow partitions and shuffle from beginning to end**

Let's take one final example.

You have an orders dataset with 1 million records and 8 initial partitions.

You want to calculate total revenue by city.

```
from pyspark.sql.functions import sumdf = spark.read.parquet("orders.parquet")filtered = df.filter(df.status == "Completed")result = (    filtered.groupBy("city")            .agg(sum("amount").alias("total_revenue")))result.show()
```

Assume the execution plan uses 8 input partitions and produces 4 shuffle partitions.

### **Step 1: Read the data**

```
             Orders Dataset
             1 Million Rows
                    |
             8 Partitions
```

### **Step 2: Filter completed orders**

Filtering is a narrow operation.

```
P1    P2    P3    P4    P5    P6    P7    P8
 |     |     |     |     |     |     |     |
Filter Filter Filter Filter Filter Filter Filter Filter
```

The filter can be performed locally on each partition.

### **Step 3: Group by city**

Spark needs records belonging to the same city together.

This requires redistribution.

```
           8 Input Partitions
                   |
            Shuffle Write
                   |
           Network / Disk
                   |
             Shuffle Read
                   |
           4 Output Partitions
```

### **Step 4: Aggregate revenue**

Each destination partition processes its assigned city records and calculates totals.

### **Step 5: Display the result**

The action `show()` requests the output.

A simplified execution structure:

```
                    JOB 1
                       |
              +--------+--------+
              |                 |
           STAGE 1           STAGE 2
              |                 |
         8 Input Tasks      4 Shuffle Tasks
              |                 |
        Read + Filter       Read Shuffle Data
              |                 |
         Shuffle Write      Aggregate Revenue
              |                 |
              +-----------------+
                                |
                            show()
                                |
                          Final Result
```

For these assumptions:

- Jobs = 1
- Stages = 2
- Stage 1 tasks = 8
- Stage 2 tasks = 4
- Total tasks = 12
- Shuffle occurs between the two stages.

Remember that the actual task count depends on the physical plan and runtime configuration.

## **14. Important differences to remember**

| Concept       | Meaning                                                 |
| ------------- | ------------------------------------------------------- |
| Partition     | Logical division of distributed data                    |
| Partitioning  | How records are distributed among partitions            |
| Task          | Processes a partition within a stage                    |
| Shuffle       | Redistributes data between partitions                   |
| Shuffle Write | Produces intermediate data for redistribution           |
| Shuffle Read  | Fetches intermediate data for the next computation      |
| Exchange      | Physical-plan operator representing data redistribution |
| Data Skew     | Uneven distribution of records across partitions        |
| repartition() | Redistributes data, generally using shuffle             |
| coalesce()    | Reduces partitions, usually without a full shuffle      |

## **Final mental model**

**Large Dataset**

Millions or billions of records

**Partitions**

Divide data into smaller pieces for parallel processing.

**Tasks and Executors**

Executors process partitions through tasks.

**Shuffle (when required)**

Redistributes records between partitions to satisfy operations such as grouping, joins, and sorting.

**New Partitions**

Downstream tasks process the redistributed data.

**The most important thing to remember:** Partitions make parallel processing possible. Shuffle redistributes data when an operation needs records from different partitions to be brought together. Shuffles are expensive because they introduce additional network communication, disk I/O, serialization, memory usage, and coordination between stages.