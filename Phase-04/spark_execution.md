# **Spark Execution: Jobs, Stages, and Tasks**

Jobs, Stages, and Tasks are the three main levels of Spark execution. They explain how Spark takes the operations written in a program and converts them into actual distributed work across executors.

The relationship between them is:

```
                 Spark Application
                        |
                 One or More Jobs
                        |
                 One or More Stages
                        |
                 One or More Tasks
                        |
                Executors process
                 Data Partitions
```

The most important thing to understand is that these are not three independent concepts. They are connected:

- A **Job** represents a computation triggered by an action.
- A **Stage** is a section of a job that Spark can execute without crossing a shuffle dependency.
- A **Task** is the smallest unit of execution scheduled to an executor. It generally processes one partition of data for that stage.

Let's understand each one from the beginning, then calculate how many jobs, stages, and tasks Spark creates in different situations.

## **1. What is a Job in Spark?**

A Job is a complete unit of computation that Spark executes when an action requests a result.

Remember the previous topic:

- Transformations define operations.
- Actions trigger execution.
- When an action triggers computation, Spark creates a job to perform the required work.

Consider this example:

```
df = spark.read.parquet("sales.parquet")filtered = df.filter(df.amount > 500)selected = filtered.select("customer_id", "amount")selected.show()
```

Here:

1. `read.parquet()` creates a DataFrame representing the source.
2. `filter()` defines a transformation.
3. `select()` defines another transformation.
4. `show()` requests a result.

The `show()` action triggers the computation required to display the records.

Conceptually:

```
       Read Sales Data
              |
       Filter amount > 500
              |
       Select customer_id, amount
              |
           show()
              |
        Spark Job Created
              |
        Actual Execution
```

The transformations describe the computation, and the action requests that Spark execute it.

### **Does every action create a job?**

Generally, an action that triggers distributed computation creates a job. However, do not assume that every action call always corresponds to exactly one job.

For example:

```
df.count()df.show()df.collect()
```

These are three separate action calls.

In a typical execution, each triggers its own job, although some higher-level operations can internally trigger multiple jobs, and some actions may not need distributed work in every situation.

For learning and execution analysis, remember:

**One action-triggered computation generally corresponds to one Spark job, but the relationship is not an absolute one-to-one rule for every internal execution.**

### **Can one Spark application have multiple jobs?**

Yes. A Spark application can execute many jobs.

Example:

```
df = spark.read.parquet("sales.parquet")# First actiondf.count()# Second actiondf.show()# Third actiondf.groupBy("city").sum("amount").show()
```

Conceptually:

```
             Spark Application
                     |
          +----------+----------+
          |          |          |
        Job 1      Job 2      Job 3
          |          |          |
        count()    show()    groupBy()
```

Each job represents a separate computation request.

One application can run hundreds or thousands of jobs during its lifetime.

## **2. What is a Stage in Spark?**

A Stage is a smaller part of a job.

Spark divides a job into stages based primarily on data dependencies and shuffle boundaries.

A stage contains multiple tasks that can generally execute in parallel.

To understand why Spark needs stages, consider how data is distributed.

Suppose you have 4 partitions:

```
          Sales Dataset
                |
       +--------+--------+
       |        |        |
      P1       P2       P3       P4
```

Each partition contains a portion of the dataset.

Now consider this operation:

```
filtered = df.filter(df.amount > 500)
```

Spark can filter each partition independently.

```
       P1       P2       P3       P4
       |        |        |        |
     Filter   Filter   Filter   Filter
       |        |        |        |
      P1'      P2'      P3'      P4'
```

No partition needs to exchange its records with another partition.

Spark can execute this work in one stage.

Now consider:

```
grouped = filtered.groupBy("city").sum("amount")
```

To calculate the total amount for each city, Spark must bring records belonging to the same city together.

These records may be spread across different partitions.

Therefore, Spark performs a shuffle.

```
       P1'       P2'       P3'       P4'
        \         |         |        /
         \        |         |       /
                  |
                Shuffle
                  |
           Redistribute Data
                  |
          Group by city
                  |
           Calculate totals
```

This introduces a shuffle dependency.

Spark generally finishes the previous stage's shuffle-map work before starting the next stage's dependent work.

Therefore, the computation is divided into separate stages.

### **Why are stages necessary?**

Because Spark needs to manage operations with different data dependencies.

- Some operations can process each partition independently.
- Other operations require data to move between partitions.
- Spark separates these portions so that shuffle dependencies are respected.

A shuffle is therefore a common stage boundary.

### **Example: Two stages**

```
result = (    df.filter(df.amount > 500)      .groupBy("city")      .sum("amount"))result.show()
```

Conceptually:

```
                  JOB 1
                    |
             +------+------+
             |             |
          STAGE 1       STAGE 2
             |             |
       Read partitions     |
             |             |
       Filter records      |
             |             |
       Shuffle write       |
             |             |
             +---- Shuffle |
                           |
                    Shuffle read
                           |
                    Group by city
                           |
                    Calculate sum
                           |
                       Result
```

Stage 1 prepares and writes the shuffle data.

Stage 2 reads the shuffled data and performs the aggregation.

In Spark's execution model, the shuffle-map stage and the stage that consumes its output are separate stages.

## **3. What is a Task in Spark?**

A Task is the smallest unit of work that Spark schedules for execution on an executor.

A task generally processes one partition of data for one stage.

Suppose Stage 1 contains four partitions:

```
                 STAGE 1
                    |
          +---------+---------+
          |         |         |
         P1        P2        P3        P4
          |         |         |         |
        Task 1    Task 2    Task 3    Task 4
          |         |         |         |
       Executor  Executor  Executor  Executor
```

Here:

- Partition 1 is processed by Task 1.
- Partition 2 is processed by Task 2.
- Partition 3 is processed by Task 3.
- Partition 4 is processed by Task 4.

So this stage has four tasks.

### **Why does Spark create one task per partition?**

Because partitions are the units into which Spark divides distributed data.

By processing different partitions independently, Spark can distribute work across multiple executors.

For example, imagine:

- Total partitions = 12
- Executors = 3
- Each executor has 2 cores available for Spark tasks.

Total concurrent task slots:

\\[ 3 \times 2 = 6 \\]

There are 12 tasks, but only 6 can run concurrently under these assumptions.

```
           Total Tasks = 12

       Concurrent Execution
       +----------------------+
       | Task 1 | Task 2      |
       | Task 3 | Task 4      |
       | Task 5 | Task 6      |
       +----------------------+

       Remaining Tasks
       +----------------------+
       | Task 7 | Task 8      |
       | Task 9 | Task 10     |
       | Task 11| Task 12     |
       +----------------------+
```

The first six tasks run, and the remaining six wait for available slots.

Once tasks finish, Spark schedules the waiting tasks.

This is how Spark processes more partitions than it has available task slots.

**Important distinction:**

- Number of partitions determines the usual number of tasks in a stage.
- Number of available task slots determines how many tasks can run concurrently.
- Number of executors and their available cores influences parallel execution capacity, not the total number of tasks.

## **4. How Jobs, Stages, and Tasks are connected**

Let's combine everything.

Suppose a job has three stages:

```
                     JOB 1
                       |
             +---------+---------+
             |         |         |
           Stage 1   Stage 2   Stage 3
             |         |         |
           4 Tasks   3 Tasks   2 Tasks
```

The total number of tasks across the job is:

\\[ 4+3+2=9 \\]

Therefore:

- Number of jobs = 1
- Number of stages = 3
- Total number of tasks = 9

Notice that tasks are counted separately for each stage.

A task belongs to a particular stage attempt. It does not continue from Stage 1 into Stage 2.

Stage 2 creates its own tasks to process the partitions produced by the previous shuffle.

## **5. All possible combinations of Jobs, Stages, and Tasks**

This is the part where many people get confused. They assume there is a fixed relationship, such as:

- One job always has one stage.
- One stage always has one task.
- One job always has a fixed number of tasks.

None of these assumptions is correct.

Let's examine the possible combinations.

### **A. Can one Job have one Stage?**

Yes.

Suppose you execute:

```
df = spark.read.parquet("sales.parquet")result = df.filter(df.amount > 500)result.show()
```

Assume the input has 4 partitions and no shuffle is required.

Conceptually:

```
              JOB 1
                |
             STAGE 1
                |
       +--------+--------+
       |        |        |
      T1       T2       T3       T4
```

Here:

- Jobs = 1
- Stages = 1
- Tasks = 4

This is a simple job with one stage.

### **B. Can one Job have multiple Stages?**

Yes. This is very common.

Consider:

```
result = (    df.filter(df.amount > 500)      .groupBy("city")      .sum("amount"))result.show()
```

The filter can be processed independently on each partition. The grouping requires a shuffle.

```
                  JOB 1
                     |
              +------+------+
              |             |
           STAGE 1       STAGE 2
              |             |
          4 Tasks        3 Tasks
              |             |
          Shuffle Write     |
              +-------------+
                Shuffle Read
```

Here:

- Jobs = 1
- Stages = 2
- Tasks = 4 + 3 = 7

One job can contain multiple stages.

### **C. Can one Stage have one Task?**

Yes.

If a stage has only one partition to process, it generally has one task.

```
             JOB 1
               |
            STAGE 1
               |
             Task 1
```

This can happen with a small dataset or a dataset that has only one partition.

### **D. Can one Stage have multiple Tasks?**

Yes. This is extremely common.

Suppose a stage has 10 partitions.

```
              STAGE 1
                  |
       +----------+----------+
       |          |          |
      T1         T2         T3
      T4         T5         T6
      T7         T8         T9
                 T10
```

The stage has 10 tasks.

They can execute in parallel if enough task slots are available.

### **E. Can one Job have many Tasks?**

Yes.

A job's tasks are distributed across all its stages.

For example:

```
                    JOB 1
                       |
            +----------+----------+
            |          |          |
          Stage 1    Stage 2    Stage 3
            |          |          |
         10 Tasks    8 Tasks    4 Tasks
```

Total tasks:

\\[ 10+8+4=22 \\]

Therefore, one job has:

- 3 stages
- 22 tasks in total

### **F. Can one Application have multiple Jobs?**

Yes. A Spark application can execute multiple jobs during its lifetime.

```
                SPARK APPLICATION
                        |
          +-------------+-------------+
          |             |             |
        Job 1         Job 2         Job 3
          |             |             |
       2 Stages      1 Stage       3 Stages
          |             |             |
       7 Tasks       4 Tasks       12 Tasks
```

Total:

- Jobs = 3
- Stages = 2 + 1 + 3 = 6
- Tasks = 7 + 4 + 12 = 23

### **Combination summary**

| Situation                       | Possible? | Explanation                            |
| ------------------------------- | --------- | -------------------------------------- |
| 1 Job → 1 Stage                 | Yes       | Simple computation without a shuffle   |
| 1 Job → Multiple Stages         | Yes       | Computation with shuffle dependencies  |
| 1 Stage → 1 Task                | Yes       | Stage processes one partition          |
| 1 Stage → Multiple Tasks        | Yes       | Stage processes multiple partitions    |
| 1 Job → 1 Task                  | Yes       | One stage containing one partition     |
| 1 Job → Multiple Tasks          | Yes       | Tasks across one or more stages        |
| Multiple Jobs → Multiple Stages | Yes       | Multiple action-triggered computations |
| Multiple Jobs → Multiple Tasks  | Yes       | Tasks from all the jobs combined       |

There is no fixed number of stages or tasks for a job. The actual count depends on the execution plan, data dependencies, partitions, and runtime optimizations.

## **6. How to calculate the number of Jobs, Stages, and Tasks**

This is the most useful part for understanding Spark execution questions.

There are three separate calculations. Do not mix them.

### **A. How to calculate the number of Jobs**

Look at the actions that trigger distributed computations.

Example:

```
df = spark.read.parquet("sales.parquet")# Action 1df.count()# Action 2df.show()# Transformationgrouped = df.groupBy("city").sum("amount")# Action 3grouped.show()# Action 4df.write.parquet("output/")
```

Under typical execution, these actions trigger separate computations.

| Operation         | Job triggered?                                                 |
| ----------------- | -------------------------------------------------------------- |
| `read.parquet()`  | Does not normally trigger a full data-processing job by itself |
| `count()`         | Yes                                                            |
| `show()`          | Yes                                                            |
| `groupBy()`       | No, transformation only                                        |
| `grouped.show()`  | Yes                                                            |
| `write.parquet()` | Yes                                                            |

Expected job count in this example: approximately 4.

**Calculation rule:**

\\[ \text{Number of Jobs} \approx \text{Number of action-triggered computations} \\]

This is a useful estimate, not a guaranteed exact formula. Some actions and internal operations can generate additional jobs, and some operations can be optimized or handled without a separate distributed job.

### **B. How to calculate the number of Stages**

Stages are determined by dependencies, especially shuffle dependencies.

Consider three examples.

**Example 1: No shuffle**

```
result = (    df.filter(df.amount > 500)      .select("customer_id", "amount"))result.show()
```

Both operations can be processed using narrow dependencies.

```
        Stage 1
           |
         Filter
           |
         Select
           |
         Tasks
```

Expected stages: 1.

**Example 2: One shuffle**

```
result = (    df.filter(df.amount > 500)      .groupBy("city")      .sum("amount"))result.show()
```

Conceptually:

```
        Stage 1
           |
         Filter
           |
      Shuffle Write
           |
      ==============
       SHUFFLE
      ==============
           |
        Stage 2
           |
       Aggregation
```

Expected stages: 2.

**Example 3: Two shuffle boundaries**

```
result = (    df.groupBy("city")      .sum("amount")      .orderBy("sum(amount)"))result.show()
```

A simplified execution may look like:

```
           Stage 1
              |
       First Shuffle
              |
           Stage 2
              |
       Second Shuffle
              |
           Stage 3
              |
         Final Result
```

Expected stages: 3 in this simplified example.

For a simple, linear execution chain:

\\[ \text{Stages} = \text{Shuffle Boundaries} + 1 \\]

This is a useful learning rule, but it is not a universal formula for every Spark execution plan.

Real execution can have branching dependencies, multiple input sources, stage reuse, adaptive query execution, and other complexities.

### **C. How to calculate the number of Tasks**

The general rule is:

\\[ \boxed{\text{Tasks in a Stage} \approx \text{Partitions processed by that Stage}} \\]

Suppose you have this execution:

```
                JOB 1
                   |
           +-------+-------+
           |               |
         Stage 1         Stage 2
           |               |
       8 Partitions     5 Partitions
```

Then:

- Stage 1 has approximately 8 tasks.
- Stage 2 has approximately 5 tasks.

Total tasks:

\\[ 8+5=13 \\]

Therefore:

\\[ \boxed{\text{Total Tasks in Job} = \sum \text{Tasks in each Stage}} \\]

The important detail is that the number of partitions can change between stages, particularly after a shuffle.

For example, the input might have 8 partitions, but after a shuffle, the next stage might have 5 partitions.

That is why you must calculate tasks separately for each stage.

## **7. Complete numerical example: Calculate everything**

Let's take one example and calculate the jobs, stages, and tasks step by step.

Suppose:

- Input dataset has 8 partitions.
- You have 4 executors.
- Each executor has 2 available task slots.
- You perform filtering, grouping, and sorting.
- You call `show()`.

Code:

```
from pyspark.sql.functions import sumdf = spark.read.parquet("sales.parquet")filtered = df.filter(df.amount > 500)grouped = filtered.groupBy("city").agg(    sum("amount").alias("total_sales"))sorted_df = grouped.orderBy("total_sales", ascending=False)sorted_df.show()
```

For this example, assume the physical plan has two shuffle boundaries and the partition counts are as follows:

- Input partitions: 8
- Partitions entering the aggregation stage: 6
- Partitions entering the final sorting stage: 4

These are illustrative numbers, not Spark defaults.

### **Step 1: Calculate Jobs**

There is one action: `show()`.

Therefore, we expect one job for this computation.

1 Job

### **Step 2: Calculate Stages**

There are two shuffle boundaries in our assumed physical plan.

For this simplified linear execution:

\\[ 2+1=3 \text{ stages} \\]

3 Stages

### **Step 3: Calculate Tasks**

| Stage     | Partitions | Tasks  |
| --------- | ---------- | ------ |
| Stage 1   | 8          | 8      |
| Stage 2   | 6          | 6      |
| Stage 3   | 4          | 4      |
| **Total** | **18**     | **18** |

Therefore:

\\[ 8+6+4=18 \text{ tasks} \\]

18 Tasks

### **Step 4: Calculate concurrent execution**

We have:

- 4 executors
- 2 task slots per executor

\\[ 4 \times 2=8 \\]

So the cluster can run approximately 8 tasks concurrently under these assumptions.

8 Concurrent Task Slots

Execution will look conceptually like this:

```
                JOB 1
                   |
          +--------+--------+
          |        |        |
        Stage 1  Stage 2  Stage 3
          |        |        |
        8 Tasks  6 Tasks  4 Tasks
          |        |        |
       8 slots  6 tasks  4 tasks
       available scheduled scheduled
          |
    Run 8 together
          |
    All Stage 1 tasks finish
          |
    Shuffle data available
          |
    Stage 2 begins
```

In Stage 1, all 8 tasks can run together because there are 8 available slots.

In Stage 2, there are only 6 tasks, so up to 6 can run together.

In Stage 3, there are 4 tasks, so up to 4 can run together.

This is the distinction between **total tasks** and **concurrent tasks**.

- Total tasks = all tasks Spark must execute.
- Concurrent tasks = tasks that can run at the same time.
- More tasks than slots means some tasks wait.

## **8. How to identify Jobs, Stages, and Tasks in a real Spark application**

Understanding the theory is one thing. You should also know how to see these numbers when Spark actually runs.

Spark provides a built-in monitoring interface called the **Spark Web UI**.

It is one of the most useful tools for understanding Spark execution.

### **A. Spark Web UI**

When you run Spark locally, the UI is usually available at:

[http://localhost:4040](http://localhost:4040?utm_source=chatgpt.com)

The UI is normally available while the Spark application is running.

If port 4040 is occupied, Spark may use another port, such as 4041.

The important tabs are:

- Jobs
- Stages
- SQL / DataFrame
- Executors
- Storage
- Environment

Let's understand the most relevant ones.

### **B. Jobs tab — Identify the number of Jobs**




The Jobs tab displays the jobs submitted by your Spark application.

You can see information such as:

| Column      | Meaning                                     |
| ----------- | ------------------------------------------- |
| Job ID      | Unique identifier of the job                |
| Description | Operation or action associated with the job |
| Submitted   | When the job started                        |
| Duration    | How long the job took                       |
| Stages      | Stages associated with the job              |
| Tasks       | Progress of tasks in the job                |
| Status      | Running, succeeded, or failed               |

For example, you might see:

```
Job ID     Stages       Tasks       Status
------------------------------------------
0          1/1          8/8         Succeeded
1          2/2          8/8         Succeeded
2          3/3          18/18       Succeeded
```

This means:

- Job 0 completed one stage and eight tasks.
- Job 1 completed two stages and eight tasks.
- Job 2 completed three stages and eighteen tasks.

The numbers shown in the UI may include stage and task progress or counts. Open the individual job to inspect the full details.

### **C. Stages tab — Identify the number of Stages and Tasks**

The Stages tab displays the stages created by Spark.

You can inspect:

- Stage ID
- Number of tasks
- Completed tasks
- Failed tasks
- Stage duration
- Input size
- Shuffle read
- Shuffle write
- Scheduling information

Example:

```
Stage ID     Tasks     Completed     Status
--------------------------------------------
0            8         8             Complete
1            6         6             Complete
2            4         4             Complete
```

This gives you the task count for each stage.

You can click a stage to see its individual task details.

For example:

```
Stage 0

Task ID       Executor       Status
------------------------------------
0             Executor 1     Success
1             Executor 2     Success
2             Executor 3     Success
3             Executor 4     Success
4             Executor 1     Success
5             Executor 2     Success
6             Executor 3     Success
7             Executor 4     Success
```

This is where you can see which executors ran the tasks and whether any tasks were slow or failed.

### **D. SQL tab — Understand the physical execution plan**



The SQL tab displays SQL and DataFrame execution details.

It can show:

- Query execution details.
- Logical and physical plans.
- Scan operations.
- Filter operations.
- Aggregations.
- Exchanges.
- Sort operations.
- Runtime statistics.

One particularly important term is **Exchange**.

In many physical plans, `Exchange` indicates a shuffle operation.

Example:

```
Sort
  |
Exchange
  |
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

Reading this plan helps you understand where shuffle boundaries occur and why Spark has divided execution into different stages.

### **E. Executors tab — Understand parallel execution**

The Executors tab helps you inspect:

- Number of executors.
- Available cores.
- Active tasks.
- Completed tasks.
- Failed tasks.
- Memory usage.
- Shuffle data.
- Storage usage.

This is where you can understand whether tasks are running in parallel and whether your cluster has enough resources.

## **9. How to identify stages and shuffles using code**

You can also inspect a DataFrame's execution plan directly from PySpark.

Consider:

```
result = (    df.filter(df.amount > 500)      .groupBy("city")      .sum("amount")      .orderBy("sum(amount)"))
```

Run:

```
result.explain("formatted")
```

Spark displays a physical execution plan.

You may see operators such as:

```
Scan parquet
Filter
HashAggregate
Exchange
HashAggregate
Exchange
Sort
```

The exact plan depends on Spark's optimizations, the data source, statistics, and configuration.

**How to interpret it:**

- `Scan`: Reads data from the source.
- `Filter`: Filters records.
- `Project`: Selects or calculates columns.
- `HashAggregate`: Performs aggregation.
- `Exchange`: Redistributes data, usually through a shuffle.
- `Sort`: Sorts records.

The presence of an `Exchange` is an important clue that a shuffle dependency exists.

However, `explain()` does not directly give you the final number of jobs and tasks. It displays the query plan. The Spark UI shows the actual execution details.

## **10. Important details that affect the actual counts**

The calculations above are useful, but actual Spark execution has a few additional details.

### **A. Does every shuffle create a new stage?**

A shuffle dependency normally creates a stage boundary.

For a simple linear execution:

```
No Shuffle:
Stage 1

One Shuffle:
Stage 1 → Stage 2

Two Shuffles:
Stage 1 → Stage 2 → Stage 3

Three Shuffles:
Stage 1 → Stage 2 → Stage 3 → Stage 4
```

However, real execution plans can be more complicated.

For example, joins can have multiple input branches. Spark can also reuse exchanges or change the execution plan at runtime.

Therefore, counting `Exchange` operators in a physical plan is useful for understanding shuffle operations, but it does not always give an exact stage count.

### **B. Can the number of tasks change after a shuffle?**

Yes.

Suppose the original DataFrame has 20 partitions.

After a shuffle, Spark might produce 10 partitions.

```
        Before Shuffle
        20 Partitions
              |
            Shuffle
              |
        After Shuffle
        10 Partitions
```

Then:

- Previous stage: approximately 20 tasks.
- Next stage: approximately 10 tasks.

The task count is calculated independently for each stage.

### **C. What is Adaptive Query Execution (AQE)?**

Adaptive Query Execution allows Spark to optimize parts of a query using runtime information gathered during execution.

For example, suppose Spark initially plans 100 shuffle partitions.

After processing shuffle statistics, it discovers that many partitions are very small.

AQE can coalesce small shuffle partitions into fewer, larger partitions.

```
       Before AQE

       100 Partitions
              |
        Runtime Statistics
              |
              v
       After AQE

        20 Partitions
```

In this simplified example, the number of tasks in the downstream stage can reduce from 100 to 20.

AQE can also change join strategies and handle certain data-skew situations.

This means the final number of tasks or stages can differ from what you initially expect from a static plan.

### **D. Are failed or retried tasks counted again?**

Suppose a stage has 8 partitions, so Spark initially schedules 8 tasks.

One task fails and Spark retries it.

```
Stage 1

Task 1  Success
Task 2  Success
Task 3  Failed → Retry → Success
Task 4  Success
Task 5  Success
Task 6  Success
Task 7  Success
Task 8  Success
```

There are 8 logical partitions to process, but 9 task attempts occurred.

This distinction matters:

- **Task count:** The number of tasks planned for the stage.
- **Task attempts:** The actual attempts, including retries or speculative copies.

The Spark UI can display task attempts separately from successful task counts.



## **12. Final rules to remember**

| What you want to calculate     | How to identify it                                              |
| ------------------------------ | --------------------------------------------------------------- |
| Number of jobs                 | Look at action-triggered computations and verify in Jobs tab    |
| Number of stages in a job      | Inspect shuffle dependencies and verify in Jobs/Stages tabs     |
| Number of tasks in a stage     | Count the partitions processed by that stage                    |
| Total tasks in a job           | Add the tasks across all its stages                             |
| Total stages in an application | Add the stages across its jobs, accounting for actual execution |
| Total tasks in an application  | Add the task counts across its stages/jobs                      |
| Concurrent tasks               | Available executor task slots, subject to resource availability |

**The complete relationship**

# **Application → Jobs → Stages → Tasks**

- An application can have multiple jobs.
- A job can have one or multiple stages.
- A stage can have one or multiple tasks.
- A task generally processes one partition in its stage.
- A shuffle is a common reason for creating a new stage.
- Available cores/task slots determine concurrent execution, not total task count.

**One final distinction:** Job, Stage, and Task are logical execution units. Executors are the processes that actually run the tasks. A job does not have its own dedicated executor, and a stage does not have its own dedicated machine. Tasks are scheduled onto whichever executors have available resources.

Once you understand this distinction, Spark's execution model becomes much easier to follow.