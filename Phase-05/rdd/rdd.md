# PySpark RDD -- Basic Revision Notes

## 1. What is an RDD?

RDD stands for **Resilient Distributed Dataset**.

It is Spark's basic data structure for working with distributed data.

An RDD is a collection of data split into **partitions**. Spark can
process those partitions across available CPU cores or machines.

Remember:

-   **Resilient**: Spark can recover lost data in many situations by
    rebuilding it from the operations used to create it.
-   **Distributed**: Data can be split across multiple partitions and
    processed in parallel.
-   **Dataset**: A collection of records (values or objects).

## 2. A simple way to picture an RDD

Suppose an RDD contains these 8 numbers:

``` text
[10, 20, 30, 40, 50, 60, 70, 80]
```

If it has 4 partitions, one possible layout is:

``` text
Partition 0: [10, 20]
Partition 1: [30, 40]
Partition 2: [50, 60]
Partition 3: [70, 80]
```

Each partition is a chunk of the RDD. Spark can schedule work on
different partitions independently.

The distribution shown above is an illustration; the exact layout
depends on how the RDD is created and transformed.

## 3. Creating an RDD

The common beginner-friendly way to create an RDD from Python data is
`parallelize()`.

``` python
numbers = [10, 20, 30, 40, 50, 60, 70, 80]

rdd = spark.sparkContext.parallelize(numbers, 4)
```

-   `numbers` is the local Python collection.
-   `parallelize()` creates an RDD from that collection.
-   `4` requests 4 partitions.

You can also create an RDD from a file:

``` python
rdd = spark.sparkContext.textFile("data.txt")
```

For a file-based RDD, the number of partitions is influenced by the file
and Spark's input settings. It is not necessarily the same as the number
of lines.

## 4. Checking an RDD

``` python
print(rdd)
print("Partitions:", rdd.getNumPartitions())
```

`getNumPartitions()` returns the number of partitions in the RDD.

To inspect which records are in each partition, you can use:

``` python
def show_partition(index, records):
    values = list(records)
    print(f"Partition {index}: {values}")
    return []

rdd.mapPartitionsWithIndex(show_partition).collect()
```

This example is for learning and debugging small datasets. It uses an
action (`collect()`), so Spark must execute the work. Avoid collecting
large datasets to the driver.

## 5. RDD operations: Transformations and actions

RDD operations are commonly divided into two groups.

### Transformations

A transformation creates a new RDD from an existing RDD. Transformations
are **lazy**: Spark records the operation, but usually does not execute
it immediately.

Examples:

  -----------------------------------------------------------------------
  Operation                           What it does
  ----------------------------------- -----------------------------------
  `map()`                             Applies a function to each record

  `filter()`                          Keeps records that pass a condition

  `flatMap()`                         Can produce zero, one, or many
                                      records from each input record

  `distinct()`                        Removes duplicate records

  `union()`                           Combines two RDDs

  `reduceByKey()`                     Combines values with the same key

  `sortBy()`                          Sorts records using a chosen key
  -----------------------------------------------------------------------

Example:

``` python
numbers = spark.sparkContext.parallelize([1, 2, 3, 4, 5])

squared = numbers.map(lambda x: x * x)
even_numbers = numbers.filter(lambda x: x % 2 == 0)
```

These lines define transformations. They do not, by themselves, require
Spark to calculate the final results.

### Actions

An action asks Spark to produce a result. An action triggers execution
of the required work.

Examples:

  Operation            What it does
  -------------------- -----------------------------------
  `collect()`          Returns all records to the driver
  `count()`            Returns the number of records
  `first()`            Returns the first record
  `take(n)`            Returns up to `n` records
  `reduce()`           Combines records using a function
  `saveAsTextFile()`   Writes the RDD to storage

Example:

``` python
print(squared.collect())
print("Number of records:", even_numbers.count())
```

**Important:** `collect()` is useful for tiny practice datasets, but can
cause driver memory problems with large datasets.

## 6. Lazy evaluation

Consider:

``` python
rdd = spark.sparkContext.parallelize([1, 2, 3, 4, 5])

result = rdd.map(lambda x: x * 10)
result = result.filter(lambda x: x > 20)

print(result.collect())
```

Spark records the `map()` and `filter()` transformations first.

When `collect()` is called, Spark executes the work needed to produce
the result.

Expected result:

``` text
[30, 40, 50]
```

This behavior is called **lazy evaluation**.

## 7. Narrow and wide transformations

This distinction helps explain Spark execution.

### Narrow transformation

A narrow transformation can calculate an output partition using data
from a limited corresponding set of input partitions. It does not
require a shuffle of data between partitions.

Examples:

-   `map()`
-   `filter()`

### Wide transformation

A wide transformation may need records from multiple input partitions to
be redistributed so that related records can be processed together. This
redistribution is called a **shuffle**.

Examples:

-   `groupByKey()`
-   `reduceByKey()`
-   `distinct()`
-   `sortBy()`

The exact execution plan depends on the operation and its
implementation.

## 8. RDDs and partitions

An RDD is split into one or more partitions.

``` python
rdd = spark.sparkContext.parallelize(
    [10, 20, 30, 40, 50, 60, 70, 80],
    4
)

print("Partition count:", rdd.getNumPartitions())
```

The requested partition count here is 4.

Useful partition-related methods:

  -----------------------------------------------------------------------
  Method                              Purpose
  ----------------------------------- -----------------------------------
  `getNumPartitions()`                Returns the number of partitions

  `repartition(n)`                    Returns an RDD with `n` partitions;
                                      involves a shuffle

  `coalesce(n)`                       Reduces partitions; normally avoids
                                      a full shuffle unless requested

  `mapPartitions()`                   Applies a function to each
                                      partition

  `mapPartitionsWithIndex()`          Applies a function to each
                                      partition and provides its index
  -----------------------------------------------------------------------

Example:

``` python
rdd2 = rdd.repartition(2)
print(rdd2.getNumPartitions())
```

`repartition()` redistributes records. It does not change the total
number of records.

## 9. RDD lineage and fault recovery

Spark remembers the sequence of transformations used to create an RDD.
This history is called **lineage**.

Example:

``` python
base = spark.sparkContext.parallelize([1, 2, 3, 4])

step1 = base.map(lambda x: x * 2)
step2 = step1.filter(lambda x: x > 4)

print(step2.collect())
```

The lineage is conceptually:

``` text
base RDD
   |
  map
   |
 filter
   |
 collect (action)
```

If a partition is lost, Spark can often rebuild it by repeating the
required operations from the lineage. This is one reason RDDs are called
resilient.

## 10. RDD versus DataFrame

  -----------------------------------------------------------------------
  RDD                                 DataFrame
  ----------------------------------- -----------------------------------
  Works with collections of           Works with named columns and rows
  Python/JVM objects

  Lower-level API                     Higher-level API

  You control transformations more    Spark can optimize many operations
  directly

  No automatic SQL-style column       Uses Spark SQL's optimization
  optimization                        engine

  Useful for learning lower-level     Usually preferred for structured
  processing or special custom        data processing
  operations
  -----------------------------------------------------------------------

For most structured data engineering tasks, DataFrames are generally the
preferred starting point. Learning RDDs helps you understand Spark's
lower-level distributed processing model.

## 11. Small runnable RDD example

Run this after creating your `SparkSession`:

``` python
# Create an RDD with 8 numbers and 4 partitions
numbers = spark.sparkContext.parallelize(
    [10, 20, 30, 40, 50, 60, 70, 80],
    4
)

# Transformation: multiply each number by 2
doubled = numbers.map(lambda x: x * 2)

# Transformation: keep numbers greater than 60
filtered = doubled.filter(lambda x: x > 60)

# Action: execute and return the small result
print("Result:", filtered.collect())

# Inspect the number of partitions
print("Partitions:", filtered.getNumPartitions())
```

Expected result:

``` text
Result: [80, 100, 120, 140, 160]
Partitions: 4
```

The transformations keep the same number of partitions in this example.

## 12. Quick revision

-   RDD = Resilient Distributed Dataset.
-   An RDD is divided into partitions.
-   `parallelize()` creates an RDD from a local Python collection.
-   `textFile()` creates an RDD from text-file input.
-   Transformations create new RDDs and are lazy.
-   Actions request results and trigger execution.
-   `map()` changes each record.
-   `filter()` keeps records matching a condition.
-   `collect()` returns records to the driver; use it only for small
    results.
-   Narrow transformations do not require a shuffle.
-   Wide transformations may require a shuffle.
-   Lineage records how an RDD was built and helps Spark recover lost
    partitions.
-   `getNumPartitions()` checks the partition count.
-   `repartition()` redistributes data and causes a shuffle.
-   `coalesce()` can reduce partitions without a full shuffle by
    default.

## 13. Important words

  -----------------------------------------------------------------------
  Term                                Simple meaning
  ----------------------------------- -----------------------------------
  RDD                                 Distributed collection of records

  Partition                           One chunk of an RDD

  Driver                              Process that runs the main
                                      application and coordinates Spark
                                      work

  Executor                            Process that runs tasks and can
                                      store data

  Transformation                      Operation that creates another RDD

  Action                              Operation that asks Spark to
                                      produce a result

  Lazy evaluation                     Waiting to execute transformations
                                      until an action needs the result

  Shuffle                             Moving data between partitions

  Lineage                             Record of the operations used to
                                      build an RDD

  Narrow transformation               Transformation that does not need a
                                      shuffle

  Wide transformation                 Transformation that may need a
                                      shuffle
  -----------------------------------------------------------------------
