# **Transformations vs Actions and Lazy Evaluation in Apache Spark**

These three concepts are closely connected and are fundamental to understanding how Spark actually executes a program.

When you write a Spark program, you might perform several operations such as filtering records, selecting columns, joining datasets, grouping records, and calculating totals.

But here is something important:

**Spark does not immediately execute every operation when you write it. It first builds a plan of what needs to be done. Actual execution generally begins when an Action is called.**

To understand this properly, let's start with Transformations.

## **1. What are Transformations?**

A Transformation is an operation that takes an existing RDD or DataFrame and produces a new RDD or DataFrame.

In simple words, transformations describe how the data should be changed.

For example, imagine you have an employee dataset:

| ID | Name   | Department | Salary |
| -- | ------ | ---------- | ------ |
| 1  | Ravi   | IT         | 40000  |
| 2  | Kumar  | HR         | 30000  |
| 3  | Arjun  | IT         | 60000  |
| 4  | Sai    | Finance    | 35000  |
| 5  | Ramesh | IT         | 50000  |

Suppose you want to:

1. Select employees from the IT department.
2. Keep only their names and salaries.
3. Calculate a 10% salary increase.

Each of these operations is a transformation.

### **Example using PySpark**

```
employees = [    (1, "Ravi", "IT", 40000),    (2, "Kumar", "HR", 30000),    (3, "Arjun", "IT", 60000),    (4, "Sai", "Finance", 35000),    (5, "Ramesh", "IT", 50000)]columns = ["id", "name", "department", "salary"]df = spark.createDataFrame(employees, columns)# Transformation 1: Filter IT employeesit_employees = df.filter(df.department == "IT")# Transformation 2: Select required columnsselected = it_employees.select("name", "salary")# Transformation 3: Calculate increased salaryfrom pyspark.sql.functions import colresult = selected.withColumn(    "new_salary",    col("salary") * 1.10)
```

At this point, we have written three transformations.

But **has Spark actually processed all the employee records? No.**

Spark has primarily recorded the operations and constructed a plan for execution. It has not yet performed the complete computation to produce the result.

We will understand why in the lazy evaluation section.

### **Important characteristics of transformations**

**1. Transformations produce new datasets**

They do not modify the original RDD or DataFrame.

For example:

```
df1 = df.filter(df.salary > 35000)df2 = df1.select("name", "salary")
```

Here:

- `df` remains the original DataFrame.
- `df1` represents the filtered DataFrame.
- `df2` represents the selected columns.

This behavior is called immutability.

**2. Transformations are generally lazy**

Writing a transformation does not immediately trigger the complete data processing operation.

Spark records the transformation so that it can plan the execution.

**3. Transformations can be chained**

You can write multiple transformations one after another.

```
result = (    df.filter(df.salary > 35000)      .select("name", "salary")      .orderBy("salary", ascending=False))
```

Spark can analyze the entire chain instead of blindly executing each line separately.

**4. Transformations can have dependencies**

A transformation depends on the data produced by an earlier operation.

For example:

```
Original DataFrame
       |
     Filter
       |
     Select
       |
     OrderBy
       |
   Final DataFrame
```

The output of one transformation becomes the input of the next.

## **2. Types of Transformations**

Spark transformations are commonly classified into two major categories:

1. Narrow Transformations
2. Wide Transformations

This classification is important because it affects how Spark distributes work across executors and whether data needs to move between partitions.

### **A. Narrow Transformations**

A Narrow Transformation is an operation in which each output partition depends on a limited number of input partitions, typically one.

This means Spark can generally process the data without redistributing it across the cluster.

Consider a dataset divided into four partitions:

```
          Original Dataset
                 |
       +---------+---------+
       |         |         |
      P1        P2        P3        P4
       |         |         |         |
       |       Filter     Filter     |
       |         |         |         |
      P1'       P2'       P3'       P4'
```

Each output partition can be calculated from its corresponding input partition.

There is no need for all executors to exchange their records with one another.

**Examples of narrow transformations:**

- `filter()`
- `map()`
- `flatMap()`
- `select()` in DataFrame processing
- `withColumn()` in many common cases

Example:

```
filtered_df = df.filter(df.salary > 35000)
```

Spark can evaluate the filter on the records within each partition independently.

**Why are narrow transformations efficient?**

Because they generally avoid a cluster-wide shuffle.

Data can often be processed locally within the executor that already holds the relevant partition.

Multiple narrow transformations can also be pipelined together in the same stage.

### **B. Wide Transformations**

A Wide Transformation is an operation in which an output partition may depend on data from multiple input partitions.

This often requires data to be redistributed between executors.

That redistribution is called a **Shuffle**.

Consider this example:

| Employee | Department | Salary |
| -------- | ---------- | ------ |
| Ravi     | IT         | 40000  |
| Kumar    | HR         | 30000  |
| Arjun    | IT         | 60000  |
| Sai      | HR         | 35000  |
| Ramesh   | IT         | 50000  |

Suppose the data is distributed across three partitions:

```
Executor 1          Executor 2          Executor 3

P1                  P2                  P3
Ravi - IT           Kumar - HR           Arjun - IT
Sai - HR            Ramesh - IT
```

Now execute:

```
result = df.groupBy("department").sum("salary")
```

Spark needs to calculate the total salary for each department.

But the IT records are spread across multiple partitions, and the HR records are also spread across multiple partitions.

Spark must bring records belonging to the same grouping key together.

Conceptually:

```
       Partition 1       Partition 2       Partition 3
            |                 |                 |
            +-----------------+-----------------+
                              |
                        Shuffle
                              |
                +-------------+-------------+
                |                           |
           Department IT              Department HR
                |                           |
          40000+60000+50000           30000+35000
                |                           |
              150000                      65000
```

The data is redistributed so that records with the same department can be aggregated together.

**Examples of wide transformations:**

- `groupBy()`
- `distinct()`
- `repartition()`
- `orderBy()`
- Many types of joins
- `reduceByKey()` in RDD processing

Not every join or operation necessarily causes a shuffle. For example, broadcast joins can avoid shuffling the large side of a join.

### **Narrow vs Wide comparison**

| Feature               | Narrow                    | Wide                                 |
| --------------------- | ------------------------- | ------------------------------------ |
| Data dependency       | Limited parent partitions | Multiple parent partitions           |
| Shuffle               | Generally no              | Usually yes                          |
| Network communication | Usually minimal           | Often required                       |
| Execution             | Can be pipelined          | Usually creates a stage boundary     |
| Performance           | Generally cheaper         | Often more expensive                 |
| Examples              | `filter`, `map`           | `groupBy`, `distinct`, `repartition` |

The most important distinction is that wide transformations often require data movement across executors, making them more expensive.

## **3. What are Actions?**

An Action is an operation that triggers Spark to execute the transformations required to produce a result.

While transformations describe what needs to happen, actions request an actual result or an output.

Let's continue with the employee example.

```
it_employees = df.filter(df.department == "IT")selected = it_employees.select("name", "salary")result = selected.withColumn(    "new_salary",    col("salary") * 1.10)
```

Until now, Spark has primarily built the execution plan.

Now execute:

```
result.show()
```

Output:

```
+------+-------+----------+
|name  |salary |new_salary|
+------+-------+----------+
|Ravi  |40000  |44000.0   |
|Arjun |60000  |66000.0   |
|Ramesh|50000  |55000.0   |
+------+-------+----------+
```

The `show()` action triggers the execution needed to produce the displayed records.

### **Common DataFrame Actions**

| Action      | Purpose                                           |
| ----------- | ------------------------------------------------- |
| `show()`    | Displays records                                  |
| `count()`   | Returns the number of rows                        |
| `collect()` | Returns all rows to the Driver                    |
| `first()`   | Returns the first row                             |
| `take(n)`   | Returns the first n rows                          |
| `head()`    | Returns the first row or requested number of rows |
| `write()`   | Writes data to an external storage system         |
| `foreach()` | Executes a function for each record               |

Example:

```
total = df.count()print(total)
```

Output:

```
5
```

Here, `count()` triggers Spark to process the required data and calculate the number of records.

### **Actions in RDD**

RDDs also have actions, but their available operations differ.

For example:

```
rdd = spark.sparkContext.parallelize([10, 20, 30, 40])# Transformationnew_rdd = rdd.map(lambda x: x * 2)# Actionresult = new_rdd.collect()print(result)
```

Output:

```
[20, 40, 60, 80]
```

`map()` creates a new RDD, whereas `collect()` triggers execution and brings the resulting elements to the Driver.

**Important:** `collect()` can cause Driver memory problems when the dataset is very large because it brings all records to the Driver. It should not be used carelessly on large datasets.

### **What exactly happens when an Action is called?**

Let's understand the internal execution flow.

```
         Spark Program
               |
        Transformations
               |
       Spark builds a plan
               |
          Action called
               |
        Execution triggered
               |
       DAG Scheduler
               |
       Divides work into
           Stages
               |
        Task Scheduler
               |
       Tasks sent to
          Executors
               |
       Executors process
         partitions
               |
         Final Result
               |
       Driver / Storage
```

A little more precisely:

1. You write transformations.
2. Spark records the operations and builds the required execution plan.
3. An action requests a result.
4. Spark prepares the execution plan. For DataFrames, Catalyst optimization and physical planning take place.
5. The DAG Scheduler divides the job into stages based on dependencies and shuffle boundaries.
6. The Task Scheduler schedules individual tasks on available executors.
7. Executors process their assigned partitions.
8. Results are returned to the Driver or written to storage, depending on the action.

This connects transformations and actions with the Spark architecture discussed earlier.

## **4. What is Lazy Evaluation?**

Lazy Evaluation means Spark delays executing transformations until an action requires their results.

This is one of the most important characteristics of Spark.

Let's understand it through a simple example.

```
df1 = df.filter(df.salary > 30000)df2 = df1.select("name", "salary")df3 = df2.filter(df.salary > 40000)print("Transformations completed")
```

You might expect Spark to:

1. Read all records.
2. Filter records with salary greater than 30000.
3. Select name and salary.
4. Filter records with salary greater than 40000.

But Spark does not necessarily perform these operations immediately.

Instead, it records the operations and builds an execution plan.

```
              Source Data
                   |
            Filter salary > 30000
                   |
             Select name, salary
                   |
            Filter salary > 40000
                   |
             Execution Plan
```

The actual execution is triggered when an action is called.

```
df3.show()
```

Now Spark executes the required computation.

### **Why does Spark use Lazy Evaluation?**

There are several important reasons.

**1. Query Optimization**

Suppose you write:

```
df1 = df.filter(df.salary > 30000)df2 = df1.select("name", "salary")df3 = df2.filter(df.salary > 40000)
```

If Spark executed every transformation immediately, it might perform unnecessary work.

But because Spark delays execution, it can examine the complete chain of operations and optimize the plan.

For example, the two filters can be combined logically:

```
salary > 30000
        AND
salary > 40000
```

This can be simplified to:

```
salary > 40000
```

The optimizer can remove the redundant condition.

This is an example of query optimization through filter simplification.

**2. Avoiding Unnecessary Computation**

Consider:

```
df1 = df.filter(df.salary > 30000)df2 = df1.select("name", "salary")df3 = df2.filter(df.salary > 40000)
```

Suppose you later decide that you only need the number of records.

You can write:

```
df3.count()
```

Spark executes the operations needed to calculate that count.

It does not need to display every record or perform unrelated work.

**3. Pipelining Operations**

Consider:

```
result = (    df.filter(df.salary > 30000)      .select("name", "salary")      .withColumn("bonus", col("salary") * 0.10))
```

Spark can combine compatible operations into an execution pipeline.

Instead of necessarily materializing an intermediate dataset after every operation, it can process the records through multiple operations efficiently.

This reduces unnecessary intermediate work.

## **5. How Lazy Evaluation, Transformations, Actions, and DAG Work Together**

Let's understand the complete concept with one practical example.

Suppose you have a large sales dataset stored in Parquet files.

You want to:

1. Read sales data.
2. Filter completed orders.
3. Select customer ID and order amount.
4. Group by customer ID.
5. Calculate total spending.
6. Display the top results.

### **Step 1: Read the data**

```
df = spark.read.parquet("sales.parquet")
```

This creates a DataFrame representing the data source. It does not necessarily read all the file contents immediately.

### **Step 2: Apply transformations**

```
completed = df.filter(df.status == "Completed")
```

Only completed orders are required.

```
selected = completed.select("customer_id", "amount")
```

Only two columns are needed.

```
grouped = selected.groupBy("customer_id").sum("amount")
```

Calculate total spending for each customer.

```
sorted_df = grouped.orderBy("sum(amount)", ascending=False)
```

Sort customers by spending.

At this point, you have described the computation.

### **Step 3: Trigger execution**

```
sorted_df.show(10)
```

Now the Action triggers the execution.

### **Step 4: Understand the execution plan**

Conceptually:

```
         Read Parquet Files
                 |
        Filter Completed Orders
                 |
        Select Required Columns
                 |
              Shuffle
                 |
         Group By Customer ID
                 |
         Calculate Total Sales
                 |
              Shuffle
                 |
          Sort by Total Sales
                 |
             show(10)
                 |
            Final Output
```

Notice that `groupBy()` and `orderBy()` generally involve shuffle operations.

Spark divides the computation into stages around the required shuffle boundaries.

The narrow operations can often be combined within a stage.

### **Step 5: Check the execution plan yourself**

Spark provides a useful method called `explain()`.

```
sorted_df.explain()
```

It displays the query execution plan.

For more detailed information:

```
sorted_df.explain("formatted")
```

You can inspect:

- Scan operations.
- Filters.
- Projections.
- Exchanges (shuffle operations).
- Aggregations.
- Sort operations.

This is useful when understanding why a Spark query is taking time.

## **6. Do multiple Actions execute the same transformations again?**

This is a very important concept.

Consider:

```
df = spark.read.parquet("sales.parquet")filtered = df.filter(df.amount > 500)filtered.count()filtered.show()
```

Here, two actions are called:

1. `count()`
2. `show()`

Without caching or persistence, Spark generally executes the required computation separately for each action.

Conceptually:

```
                  Filtered DataFrame
                         |
                +--------+--------+
                |                 |
              count()           show()
                |                 |
             Job 1              Job 2
                |                 |
         Execute filter     Execute filter
```

Spark does not automatically save every intermediate result for reuse.

This can result in repeated processing.

### **How can we avoid repeated computation?**

Spark provides `cache()` and `persist()`.

Example:

```
filtered = df.filter(df.amount > 500)filtered.cache()filtered.count()filtered.show()
```

When `count()` runs, the filtered DataFrame is computed and cached according to its storage level.

When `show()` runs, Spark can reuse the cached data if it remains available.

Important details:

- `cache()` is lazy; it does not immediately load data into memory.
- An action is needed to materialize the cached data.
- Cached data can be evicted or lost, in which case Spark may recompute it using lineage.
- Caching is useful when the same intermediate result is reused multiple times.
- Caching unnecessary data consumes memory and can reduce performance.

## **7. Can one Action trigger multiple jobs?**

Yes.

A Spark application can contain multiple jobs, and a single high-level operation can sometimes trigger more than one job internally.

For example:

```
df.show()
```

Usually triggers a Spark job to retrieve the required rows.

However, some operations, such as certain DataFrame writes or SQL operations, may internally execute multiple jobs.

Also, some actions can involve more than one stage within a job.

Remember these relationships:

| Concept         | Meaning                                            |
| --------------- | -------------------------------------------------- |
| Transformation  | Defines a new dataset from existing data           |
| Action          | Requests a result or output and triggers execution |
| Lazy evaluation | Delays transformations until execution is required |
| Job             | Work triggered by an action                        |
| Stage           | Group of tasks separated by shuffle dependencies   |
| Task            | Unit of work that processes a partition            |

A simplified relationship:

```
Spark Application
       |
       +-------- Job 1 (Action)
       |             |
       |          Stage 1
       |             |
       |          Stage 2
       |
       +-------- Job 2 (Action)
                     |
                  Stage 1
                     |
                  Stage 2
```

## **8. Important differences to remember**

| Transformation                                 | Action                                        |
| ---------------------------------------------- | --------------------------------------------- |
| Creates a new RDD/DataFrame                    | Produces a result or output                   |
| Generally lazy                                 | Triggers execution                            |
| Describes what should happen                   | Requests the computation                      |
| Can be chained                                 | Often marks a point where execution is needed |
| Examples: `filter`, `map`, `select`, `groupBy` | Examples: `count`, `show`, `collect`, `write` |

One detail: `groupBy()` is a transformation even though it often requires a shuffle. The shuffle is performed when an action triggers the relevant computation.

## **9. Common misunderstandings**

**1. Does every transformation create a Spark job?**

No. Transformations generally contribute to an execution plan. An action triggers the work.

**2. Does every action create exactly one stage?**

No. A job can contain multiple stages because of shuffle dependencies.

**3. Does lazy evaluation mean Spark does nothing at all when reading data?**

Not necessarily. Some operations can perform metadata or schema inference work, inspect file listings, or interact with the source. Lazy evaluation primarily means that Spark delays the actual distributed computation of transformations until required.

**4. Is every transformation lazy?**

RDD transformations and DataFrame transformations are generally lazy. However, certain APIs may perform eager metadata operations or other work. It is important to distinguish these from executing the complete distributed data computation.

**5. Does caching trigger execution?**

No. `cache()` marks a dataset for caching. An action is still required to compute and materialize it.

## **Final mental model**

**Transformations**

Describe how data should be changed

filter · select · map · groupBy

**Lazy Evaluation**

Spark delays distributed execution and builds an execution plan.

**Action**

Requests a result or output and triggers execution.

count · show · collect · write

**DAG Scheduler and Task Scheduler**

Build stages and schedule tasks.

**Executors**

Process partitions in parallel and produce the result.

**The central idea:** Transformations define the work, lazy evaluation delays that work so Spark can optimize it, and actions trigger the execution of the required computation.