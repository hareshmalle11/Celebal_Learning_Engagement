# **PySpark RDD Operations – Learning List**



## **1. Creating RDDs**

| Operation          | Input                           | Output                      | How it works                                   |
| ------------------ | ------------------------------- | --------------------------- | ---------------------------------------------- |
| `parallelize()`    | Python collection (list, tuple) | RDD                         | Converts a local collection into an RDD.       |
| `textFile()`       | File path                       | RDD of strings              | Reads a text file and creates an RDD of lines. |
| `wholeTextFiles()` | File or directory path          | RDD of (file path, content) | Reads each file as one complete string.        |
| `emptyRDD()`       | SparkContext                    | Empty RDD                   | Creates an RDD without records.                |

## **2. Basic Transformations**

| Operation        | Input                   | Output                      | How it works                                            |
| ---------------- | ----------------------- | --------------------------- | ------------------------------------------------------- |
| `map()`          | Each individual record  | One output per input record | Applies a function to every record.                     |
| `filter()`       | Each record + condition | Matching records            | Keeps records that satisfy a condition.                 |
| `flatMap()`      | Each record             | Zero or more output records | Converts one input record into multiple output records. |
| `distinct()`     | RDD with duplicates     | RDD with unique records     | Removes duplicate records.                              |
| `sample()`       | RDD                     | Sampled RDD                 | Selects a portion of records randomly.                  |
| `union()`        | Two RDDs                | Combined RDD                | Combines records from both RDDs.                        |
| `intersection()` | Two RDDs                | Common records              | Returns records present in both RDDs.                   |
| `subtract()`     | Two RDDs                | Difference RDD              | Removes records found in the second RDD.                |
| `cartesian()`    | Two RDDs                | Pair combinations           | Generates every possible combination of records.        |

## **3. Pair RDD Operations**

A Pair RDD contains records in key-value format.

| Operation          | Input                  | Output                    | How it works                                                                          |
| ------------------ | ---------------------- | ------------------------- | ------------------------------------------------------------------------------------- |
| `reduceByKey()`    | (key, value) pairs     | Aggregated pairs          | Combines values belonging to the same key.                                            |
| `groupByKey()`     | (key, value) pairs     | (key, iterable of values) | Groups all values belonging to the same key.                                          |
| `sortByKey()`      | Key-value pairs        | Sorted key-value pairs    | Sorts records based on their keys.                                                    |
| `mapValues()`      | Key-value pairs        | Modified values           | Applies a function only to values.                                                    |
| `flatMapValues()`  | Key-value pairs        | Multiple values per key   | Generates multiple values while retaining each key.                                   |
| `keys()`           | Pair RDD               | Keys RDD                  | Extracts keys.                                                                        |
| `values()`         | Pair RDD               | Values RDD                | Extracts values.                                                                      |
| `join()`           | Two Pair RDDs          | Joined pairs              | Matches records with the same key in both RDDs.                                       |
| `leftOuterJoin()`  | Two Pair RDDs          | Left outer joined pairs   | Keeps all keys from the left RDD.                                                     |
| `rightOuterJoin()` | Two Pair RDDs          | Right outer joined pairs  | Keeps all keys from the right RDD.                                                    |
| `fullOuterJoin()`  | Two Pair RDDs          | Full outer joined pairs   | Keeps keys from both RDDs.                                                            |
| `combineByKey()`   | Key-value pairs        | Aggregated pairs          | Provides custom aggregation for each key.                                             |
| `aggregateByKey()` | Key-value pairs        | Aggregated pairs          | Aggregates values per key using separate within-partition and across-partition logic. |
| `foldByKey()`      | Key-value pairs        | Aggregated pairs          | Aggregates values per key using an associative operation and a zero value.            |
| `partitionBy()`    | Pair RDD + partitioner | Partitioned Pair RDD      | Distributes records according to their keys.                                          |

## **4. Actions**

Actions trigger execution and return results or write data.

| Operation              | Input                        | Output             | How it works                                        |
| ---------------------- | ---------------------------- | ------------------ | --------------------------------------------------- |
| `collect()`            | RDD                          | Python list        | Returns all records to the driver.                  |
| `count()`              | RDD                          | Integer            | Returns the number of records.                      |
| `first()`              | RDD                          | One record         | Returns the first record.                           |
| `take()`               | RDD + number                 | List               | Returns the requested number of records.            |
| `takeOrdered()`        | RDD + number                 | Sorted list        | Returns the smallest records according to ordering. |
| `top()`                | RDD + number                 | Sorted list        | Returns the largest records.                        |
| `reduce()`             | RDD + function               | Single value       | Combines all records into one result.               |
| `fold()`               | RDD + zero value + function  | Single value       | Aggregates records using a zero value.              |
| `aggregate()`          | RDD + zero value + functions | Single result      | Performs custom aggregation.                        |
| `foreach()`            | RDD + function               | No returned result | Executes a function on each record.                 |
| `foreachPartition()`   | RDD + function               | No returned result | Executes a function on each partition.              |
| `saveAsTextFile()`     | RDD + output path            | Output files       | Saves RDD records as text files.                    |
| `saveAsSequenceFile()` | Pair RDD + output path       | Sequence files     | Saves key-value records in SequenceFile format.     |

## **5. Partition Operations**

| Operation                  | Input                         | Output       | How it works                                                             |
| -------------------------- | ----------------------------- | ------------ | ------------------------------------------------------------------------ |
| `getNumPartitions()`       | RDD                           | Integer      | Returns the number of partitions.                                        |
| `glom()`                   | RDD                           | RDD of lists | Groups all records within each partition into a list.                    |
| `mapPartitions()`          | Iterator of partition records | RDD          | Applies a function once per partition.                                   |
| `mapPartitionsWithIndex()` | Partition index + iterator    | RDD          | Applies a function per partition and provides its index.                 |
| `repartition()`            | RDD + partition count         | RDD          | Changes the partition count, involving a shuffle.                        |
| `coalesce()`               | RDD + partition count         | RDD          | Changes the partition count, usually reducing it without a full shuffle. |
| `partitionBy()`            | Pair RDD + partitioner        | Pair RDD     | Redistributes records according to keys.                                 |

## **6. RDD Information and Execution**

| Operation / Concept        | What it tells you                                                                              |
| -------------------------- | ---------------------------------------------------------------------------------------------- |
| `getNumPartitions()`       | Number of partitions.                                                                          |
| `toDebugString()`          | RDD lineage and dependency information.                                                        |
| `mapPartitionsWithIndex()` | Which records belong to which partition.                                                       |
| `getStorageLevel()`        | Current storage configuration.                                                                 |
| `persist()`                | Stores an RDD using a selected storage level.                                                  |
| `cache()`                  | Marks an RDD for caching.                                                                      |
| `unpersist()`              | Removes persisted data.                                                                        |
| Lazy evaluation            | Transformations are not executed immediately.                                                  |
| Lineage                    | Tracks how an RDD was created.                                                                 |
| Narrow dependency          | A child partition depends on a limited number of parent partitions.                            |
| Wide dependency            | A child partition depends on data from multiple parent partitions; typically involves shuffle. |
| Shuffle                    | Redistributes data across partitions.                                                          |
| Fault tolerance            | RDD lineage allows lost partitions to be recomputed.                                           |
