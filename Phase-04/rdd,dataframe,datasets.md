# **RDDs vs DataFrames vs Datasets in Apache Spark**

To understand the difference between RDDs, DataFrames, and Datasets, first understand one important thing:

**Spark needs a way to represent and process data across multiple machines.**

Spark provides three major data abstractions for working with distributed data:

1. **RDD (Resilient Distributed Dataset)**
2. **DataFrame**
3. **Dataset**

All three allow distributed processing, but they differ in how data is represented, how Spark understands it, and how Spark optimizes execution.

## **1. RDD (Resilient Distributed Dataset)**

RDD is the fundamental data abstraction in Apache Spark. It was the original core API introduced in early Spark.

An RDD is a distributed collection of objects that is divided into multiple partitions and processed across a cluster.

Let's break down the name.

- **Resilient:** It can recover lost data using its lineage information.
- **Distributed:** Data is spread across multiple machines in a cluster.
- **Dataset:** It represents a collection of records or objects.

### **How does an RDD work?**

Imagine you have a file containing 1 million sales records.

Instead of processing all records on one machine, Spark divides the data into partitions.

```
              Sales Dataset
              1 Million Records
                     |
              Spark creates RDD
                     |
          Distributed Partitions
                     |
          +----------+----------+
          |          |          |
       Part 1     Part 2     Part 3
       3.3 lakh   3.3 lakh   3.4 lakh
          |          |          |
       Executor   Executor   Executor
          1          2          3
          |          |          |
       Process    Process    Process
       records    records    records
```

Each partition is processed independently by tasks running on executors.

An RDD can contain ordinary programming-language objects such as integers, strings, tuples, or custom objects.

For example:

```
numbers = [10, 20, 30, 40, 50]rdd = spark.sparkContext.parallelize(numbers)print(rdd.collect())
```

Output:

```
[10, 20, 30, 40, 50]
```

Here:

- `parallelize()` converts a local collection into an RDD.
- Spark distributes the collection across partitions.
- `collect()` brings all the results back to the Driver.

### **Transformations in RDD**

RDD operations are divided into two categories.

**1. Transformations**

Transformations create a new RDD from an existing RDD.

Examples:

- `map()`
- `filter()`
- `flatMap()`
- `distinct()`
- `reduceByKey()`

Example:

```
numbers = [10, 20, 30, 40, 50]rdd = spark.sparkContext.parallelize(numbers)result = rdd.filter(lambda x: x > 20)print(result.collect())
```

Output:

```
[30, 40, 50]
```

The `filter()` transformation checks each element and retains only values greater than 20.

Notice that the original RDD is not modified. A new RDD is returned.

**2. Actions**

Actions trigger the actual execution of transformations and return a result or write data.

Examples:

- `collect()`
- `count()`
- `first()`
- `take()`
- `reduce()`
- `saveAsTextFile()`

Example:

```
rdd = spark.sparkContext.parallelize([10, 20, 30, 40])result = rdd.count()print(result)
```

Output:

```
4
```

When `count()` is called, Spark executes the required computation.

### **How does RDD recover from failures?**

RDD uses a concept called **Lineage**.

Lineage means Spark remembers the sequence of transformations used to create an RDD.

For example:

```
Original Data
     |
    RDD1
     |
   filter()
     |
    RDD2
     |
    map()
     |
    RDD3
```

Suppose the partition belonging to RDD3 is lost because an executor fails.

Spark can use the lineage information to recreate that partition by applying the required transformations again to the original data.

This is why RDD is called *Resilient*.

### **Important characteristics of RDD**

- Data is distributed across partitions.
- Supports parallel processing.
- Can contain objects of different structures.
- Provides low-level control over data processing.
- Uses lineage for fault recovery.
- Supports transformations and actions.
- Does not automatically understand the internal structure of custom objects in the same way Spark SQL understands table columns.

## **2. DataFrame**

A DataFrame is a distributed collection of data organized into named columns, similar to a table in a relational database.

It was introduced to provide a more structured and optimized way of processing data.

Consider an e-commerce sales dataset:

| order_id | customer | city      | amount |
| -------- | -------- | --------- | ------ |
| 101      | Ravi     | Hyderabad | 500    |
| 102      | Kumar    | Chennai   | 800    |
| 103      | Arjun    | Hyderabad | 300    |
| 104      | Sai      | Mumbai    | 900    |

A DataFrame represents this data using rows and named columns.

Unlike an RDD, Spark understands the structure of a DataFrame.

It knows:

- Column names: `order_id`, `customer`, `city`, `amount`
- Data types: integer, string, double, etc.
- Schema: the overall structure of the dataset.

### **Creating a DataFrame**

```
data = [    (101, "Ravi", "Hyderabad", 500),    (102, "Kumar", "Chennai", 800),    (103, "Arjun", "Hyderabad", 300),    (104, "Sai", "Mumbai", 900)]columns = ["order_id", "customer", "city", "amount"]df = spark.createDataFrame(data, columns)df.show()
```

Output:

```
+--------+--------+----------+------+
|order_id|customer|city      |amount|
+--------+--------+----------+------+
|101     |Ravi    |Hyderabad |500   |
|102     |Kumar   |Chennai   |800   |
|103     |Arjun   |Hyderabad |300   |
|104     |Sai     |Mumbai    |900   |
+--------+--------+----------+------+
```

You can also inspect its schema:

```
df.printSchema()
```

Output:

```
root
 |-- order_id: long
 |-- customer: string
 |-- city: string
 |-- amount: long
```

This schema is important because Spark knows what each column represents and its data type.

### **DataFrame operations**

DataFrames provide operations similar to SQL.

For example, suppose you want to find the total sales amount for each city.

```
from pyspark.sql.functions import sumresult = df.groupBy("city").agg(    sum("amount").alias("total_sales"))result.show()
```

Output:

```
+----------+-----------+
|city      |total_sales|
+----------+-----------+
|Hyderabad |800        |
|Chennai   |800        |
|Mumbai    |900        |
+----------+-----------+
```

You can perform operations such as:

- `select()` – choose columns.
- `filter()` – filter rows.
- `groupBy()` – group records.
- `join()` – combine DataFrames.
- `orderBy()` – sort records.
- `agg()` – perform aggregations.

### **The important part: How Spark optimizes DataFrames**

This is the biggest difference between RDDs and DataFrames.

When you write DataFrame code, Spark does not simply execute each line independently.

It analyzes the operations, creates an execution plan, and optimizes that plan before execution.

This is handled primarily by **Catalyst Optimizer** and **Tungsten execution improvements**.

Let's understand them.

#### **A. Catalyst Optimizer**

Catalyst is Spark SQL's query optimization framework.

It examines the operations you request and determines an efficient way to execute them.

For example:

```
result = (    df.filter(df.amount > 500)      .select("customer", "amount"))
```

You have requested:

1. Filter records where amount is greater than 500.
2. Select only customer and amount columns.

Spark analyzes these operations and creates a logical plan.

Conceptually:

```
              Original DataFrame
                      |
                 Filter amount > 500
                      |
             Select customer, amount
                      |
                 Final Result
```

Catalyst can apply optimizations such as:

**1. Predicate Pushdown**

Suppose you have a large dataset with 100 million records.

You only need records where `amount > 500`.

Instead of reading and processing every available record when the data source supports predicate pushdown, Spark can push the filter closer to the data source.

```
Without Predicate Pushdown:

Read 100 Million Records
          |
       Filter
          |
   Keep 20 Million


With Predicate Pushdown:

Push Filter to Data Source
          |
 Read Matching Records
          |
   Process 20 Million
```

This reduces unnecessary data reading and processing when the source supports it.

**2. Projection Pruning**

Suppose a dataset has 50 columns, but your query requires only 2 columns.

Spark can avoid reading unnecessary columns when the data source supports column pruning.

```
Original Dataset:
50 Columns

       |
       v

Required Columns:
customer, amount

       |
       v

Read Only Required Columns
```

This reduces the amount of data processed.

**3. Constant Folding**

Suppose your query contains:

```
df.filter(df.amount > (100 + 200))
```

Spark can calculate `100 + 200` during optimization.

It effectively becomes:

```
df.filter(df.amount > 300)
```

There is no need to repeat that constant calculation for every record.

**4. Join Optimization**

Spark can examine join operations and choose an execution strategy based on factors such as table sizes, statistics, and available memory.

For example, it may choose a broadcast join when one side of the join is sufficiently small.

These are examples of how Catalyst improves query execution.

#### **B. Tungsten**

Tungsten is the name associated with Spark's execution-engine improvements.

Its goal is to improve CPU and memory efficiency.

Some important areas include:

- Efficient memory management.
- Reduced object creation.
- Better CPU utilization.
- Whole-stage code generation.
- More efficient execution of SQL operations.

**Whole-stage code generation** is particularly important.

Instead of executing multiple small operations with unnecessary overhead, Spark can generate optimized Java bytecode that combines compatible operations into a more efficient execution pipeline.

For example:

```
Read Data
    |
  Filter
    |
  Select
    |
  Calculate
    |
  Output
```

Spark may combine several compatible operations into a generated execution pipeline.

This reduces some of the overhead associated with processing records through separate operators.

A distinction worth remembering: Catalyst handles query planning and optimization, while Tungsten refers to execution-engine improvements. They are related parts of Spark SQL's performance architecture, not two names for the same thing.

## **3. Dataset**

A Dataset is a distributed collection of strongly typed objects.

It combines features of RDDs and DataFrames:

- Like an RDD, it works with objects and provides type safety.
- Like a DataFrame, it uses Spark SQL's optimized execution engine.

To understand this, first understand what type safety means.

### **What is type safety?**

Suppose you have a customer object:

```
customer = {    "name": "Ravi",    "age": 25}
```

You expect `age` to be a number.

But if the value is accidentally stored as a string:

```
customer = {    "name": "Ravi",    "age": "twenty-five"}
```

You may encounter errors when performing numerical operations.

A strongly typed programming language can catch many such mistakes during compilation, before the program runs.

Datasets provide compile-time type safety through typed APIs.

### **Example using Scala**

Datasets are primarily associated with Scala and Java APIs.

Consider a Scala case class:

```
case class Employee(
    id: Int,
    name: String,
    salary: Double
)
```

Create a Dataset:

```
val employees = Seq(
    Employee(1, "Ravi", 30000),
    Employee(2, "Kumar", 40000),
    Employee(3, "Arjun", 50000)
)

val ds = spark.createDataset(employees)
```

Here, each record is an `Employee` object.

Spark knows the expected structure and types of these objects.

You can perform operations:

```
val result = ds.filter(_.salary > 35000)

result.show()
```

The compiler can check that `salary` is a valid property of `Employee` and that the expression is type-compatible.

### **What about PySpark?**

This is an important distinction.

PySpark does not provide the same strongly typed Dataset API available in Scala and Java.

In PySpark:

- RDDs are available.
- DataFrames are available.
- The Scala/Java typed Dataset API is not exposed as an equivalent Python API.

A PySpark DataFrame is internally related to Spark SQL's Dataset API, but that does not make it a strongly typed Python Dataset.

## **4. RDD vs DataFrame vs Dataset**

Now compare all three.

| Feature            | RDD                                         | DataFrame                             | Dataset                                  |
| ------------------ | ------------------------------------------- | ------------------------------------- | ---------------------------------------- |
| Structure          | Collection of objects                       | Rows and named columns                | Collection of typed objects              |
| Schema             | No predefined SQL schema                    | Has schema                            | Has a defined object type                |
| Type safety        | Depends on language and object types        | Not compile-time typed by column      | Compile-time type safety in Scala/Java   |
| Optimization       | Limited automatic SQL optimization          | Catalyst and Spark SQL optimizations  | Catalyst and Spark SQL optimizations     |
| Processing level   | Low-level                                   | Higher-level, structured              | Higher-level, typed                      |
| Performance        | Can involve more object-processing overhead | Generally highly optimized            | Optimized execution with typed objects   |
| API support        | Scala, Java, Python, R                      | Scala, Java, Python, R                | Mainly Scala and Java                    |
| Typical operations | `map`, `filter`, `reduce`                   | `select`, `filter`, `groupBy`, `join` | Typed transformations and SQL operations |

## **5. Why are DataFrames preferred today?**

The main reason is that DataFrames provide structured data processing while allowing Spark to optimize execution.

Consider a practical example.

You have an e-commerce dataset containing:

- 100 million orders.
- Customer information.
- Product details.
- Payment information.

You want to calculate total revenue for each customer.

### **Using RDD**

You may need to write lower-level transformations:

```
orders = [    (101, "Ravi", 500),    (102, "Kumar", 800),    (103, "Ravi", 300)]rdd = spark.sparkContext.parallelize(orders)result = (    rdd.map(lambda x: (x[1], x[2]))       .reduceByKey(lambda a, b: a + b))print(result.collect())
```

Output:

```
[("Ravi", 800), ("Kumar", 800)]
```

You explicitly define how records are mapped and combined.

Spark does not have the same SQL-level understanding of these arbitrary Python objects and transformations that it has of a DataFrame query.

### **Using DataFrame**

```
from pyspark.sql.functions import sumresult = (    df.groupBy("customer")      .agg(sum("amount").alias("total_revenue")))result.show()
```

The code directly expresses what result is required.

Spark understands:

- The `customer` column.
- The `amount` column.
- The aggregation operation.
- The schema and data types.
- The relationships between operations.

Catalyst can analyze the query and optimize its execution.

### **Main reasons**

**1. Automatic query optimization**

Catalyst optimizes DataFrame queries using logical and physical planning.

**2. Better execution efficiency**

Spark SQL can use optimized execution techniques, including whole-stage code generation and efficient memory handling.

**3. Easier to write and understand**

Operations such as joins, aggregations, filtering, and sorting can be expressed using familiar SQL-like operations.

**4. Schema awareness**

Spark knows the names and data types of columns. This enables optimizations such as column pruning and predicate pushdown where supported.

**5. Integration with SQL**

You can register a DataFrame as a temporary SQL view and query it using SQL.

```
df.createOrReplaceTempView("orders")result = spark.sql("""    SELECT customer, SUM(amount) AS total_revenue    FROM orders    GROUP BY customer""")result.show()
```

Both the DataFrame API and Spark SQL can use the same Spark SQL optimization framework.

## **6. Does this mean RDDs are outdated?**

No. RDDs are still supported and useful for certain situations.

RDDs provide lower-level control over distributed processing.

For example:

- Processing unstructured data.
- Performing custom transformations that are difficult to express through DataFrame operations.
- Working with low-level distributed programming logic.
- Using existing RDD-based applications.

However, RDD operations generally do not benefit from the full set of relational query optimizations available to DataFrame operations.

Similarly, Datasets are useful when strongly typed object-oriented programming is important, particularly in Scala and Java applications.

## **7. Complete mental picture**

```
              APACHE SPARK
                   |
          Data Processing APIs
                   |
       +-----------+-----------+
       |           |           |
      RDD       DataFrame    Dataset
       |           |           |
  Distributed   Structured   Typed
   Objects        Rows       Objects
       |           |           |
  Low-level    Catalyst     Catalyst
  Operations   Optimizer    Optimizer
       |           |           |
  Lineage      Optimized    Optimized
  Recovery     Execution    Execution
       |           |           |
       +-----------+-----------+
                   |
             Spark Cluster
                   |
          Driver and Executors
                   |
          Distributed Processing
```

The key distinction is:

- **RDD:** You work with distributed objects and define lower-level transformations.
- **DataFrame:** You work with structured rows and columns, allowing Spark to understand and optimize your queries.
- **Dataset:** You work with strongly typed objects while benefiting from Spark SQL's optimized execution engine.

**The most important point:** DataFrames are preferred in modern Spark applications because they provide a structured API that Spark can understand, optimize, and execute efficiently.