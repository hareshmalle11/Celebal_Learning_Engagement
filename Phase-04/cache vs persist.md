# **Spark Caching and Persistence (**`cache()`**&#x20;and&#x20;**`persist()`**)**

Caching and persistence are techniques in Apache Spark used to **store the result of a computation so that Spark does not need to calculate it again every time it is required.**

They are particularly useful when the same DataFrame or RDD is used multiple times in a program.

To understand why they are needed, first consider how Spark normally works.

## **1. Why do we need caching?**

Spark uses lazy evaluation. When transformations are applied to a DataFrame, Spark builds a logical execution plan. It does not immediately calculate the result.

Consider this example:

```
df = spark.read.csv("employees.csv", header=True, inferSchema=True)filtered_df = df.filter(df.salary > 30000)# First actionfiltered_df.count()# Second actionfiltered_df.show()# Third actionfiltered_df.groupBy("department").count().show()
```

What happens here?

1. Spark reads the CSV file.
2. It applies the salary filter.
3. It calculates the count.
4. When `show()` runs, Spark may read the CSV and apply the filter again.
5. When the department aggregation runs, Spark may again read the CSV and apply the filter.

Each action triggers execution of the required computation. Without caching, Spark may repeat the same upstream work.

Conceptually:

**Without caching**

**Read employees.csv**

**Filter salary greater than 30,000**

**Action 1**

`count()`

**Action 2**

`show()`

**Action 3**

`groupBy()`

The required upstream computation can be repeated for each action.

If the filtered DataFrame takes considerable time to calculate, repeating that work can be expensive.

This is where caching helps.

## **2. What is caching?**

Caching means storing the result of a computation after it has been executed, so that Spark can reuse the stored result instead of recalculating the entire computation.

For example:

```
filtered_df = df.filter(df.salary > 30000)filtered_df.cache()filtered_df.count()filtered_df.show()filtered_df.groupBy("department").count().show()
```

What happens now?

1. `cache()` marks the DataFrame for caching. It does not immediately calculate and store the data.
2. `count()` triggers execution.
3. Spark reads the source and applies the filter.
4. Spark stores the computed filtered partitions in cache.
5. Later actions can reuse those cached partitions instead of repeating the source read and filter.

Conceptually:

**With caching**

**Read employees.csv**

**Filter salary greater than 30,000**

**Cached DataFrame**

Computed partitions are stored for reuse.

**Action 1**

`count()`

**Action 2**

`show()`

**Action 3**

`groupBy()`

Subsequent actions can read the cached data rather than recomputing the filtered DataFrame.

An important point: caching does not mean Spark permanently stores the DataFrame. It stores computed partitions temporarily, generally in executor memory or another configured storage level.

## **3. What exactly happens internally when&#x20;**`cache()`**&#x20;is called?**

Consider:

```
filtered_df = df.filter(df.salary > 30000)filtered_df.cache()
```

At this point, Spark has not necessarily executed the filter or loaded the result into memory.

It registers the DataFrame for caching.

The actual process begins when an action is called:

```
filtered_df.count()
```

The process is:

1. Spark starts executing the DataFrame's physical plan.
2. It reads the required source data.
3. It applies the filter.
4. It divides the resulting data into partitions.
5. As partitions are computed, Spark stores them according to the selected storage level.
6. When another action needs the same cached DataFrame, Spark checks for cached partitions and reuses them.

**Important:** Spark caches partitions, not one single giant DataFrame object in memory. Different partitions can be stored on different executors.

Also, caching is not an absolute guarantee that every partition will remain available. If an executor is lost or memory is needed for other work, cached partitions may be removed. Spark can recompute missing partitions from their lineage.

## **4.&#x20;**`cache()`**&#x20;vs&#x20;**`persist()`

These two methods are closely related.

- `cache()` tells Spark to store the computed result using its default storage level.
- `persist()` also stores the computed result, but lets you specify the storage level.

Example:

```
# Cachedf.cache()# Persistdf.persist()
```

In PySpark DataFrames, `cache()` is effectively equivalent to calling `persist()` with the default DataFrame storage level.

For modern Spark SQL DataFrames, the default is generally `MEMORY_AND_DISK_DESER`.

This means Spark attempts to keep cached data in memory and can store partitions on disk if they do not fit in memory.

### **Storage levels available in Spark**

A storage level determines where and how Spark stores the cached partitions.

| Storage level       | Meaning                                                                    |
| ------------------- | -------------------------------------------------------------------------- |
| `MEMORY_ONLY`       | Store in memory. Partitions that cannot fit may be recomputed when needed. |
| `MEMORY_AND_DISK`   | Store in memory; spill partitions that do not fit to disk.                 |
| `DISK_ONLY`         | Store cached partitions on disk.                                           |
| `MEMORY_ONLY_2`     | Store in memory with two replicas.                                         |
| `MEMORY_AND_DISK_2` | Store in memory and disk with two replicas.                                |

The exact available options and defaults can depend on the Spark API and version.

Example with `persist()`:

```
from pyspark import StorageLeveldf.persist(StorageLevel.MEMORY_AND_DISK)
```

Here, Spark tries to store the DataFrame in memory and uses disk for partitions that cannot fit.

Another example:

```
df.persist(StorageLevel.DISK_ONLY)
```

Here, cached partitions are stored on disk rather than relying on memory.

### **Why do we have different storage levels?**

Imagine a DataFrame containing 100 GB of data, but the available executor memory for caching is only 20 GB.

If you use a memory-only storage level, all 100 GB cannot fit in memory. Some partitions will not remain cached and may need to be recomputed.

With a memory-and-disk storage level, Spark can retain some partitions in memory and store the remaining partitions on disk.

Disk is generally slower than memory, but reading cached data from disk can still avoid repeating an expensive computation or reading and processing the original source.

## **5. What is the difference between cache and persist?**

| Feature             | `cache()`           | `persist()`               |
| ------------------- | ------------------- | ------------------------- |
| Purpose             | Store computed data | Store computed data       |
| Storage level       | Uses default        | Can specify storage level |
| Flexibility         | Less control        | More control              |
| Execution           | Lazy                | Lazy                      |
| Removes cached data | `unpersist()`       | `unpersist()`             |

Example:

```
df.cache()
```

Equivalent default-level usage:

```
df.persist()
```

Custom storage level:

```
df.persist(StorageLevel.MEMORY_AND_DISK)
```

The main difference is control over the storage level, not the underlying purpose.

## **6. When should caching and persistence be used?**

The key question is:

**Will the same computed DataFrame or RDD be used multiple times, and is recomputing it expensive?**

Consider these situations.

**Situation 1: Reusing a filtered DataFrame**

```
filtered_df = df.filter(df.salary > 30000)filtered_df.cache()filtered_df.count()filtered_df.show()filtered_df.groupBy("department").count().show()
```

The same filtered result is needed by three actions. Caching can avoid repeating the filtering and upstream work.

**Situation 2: Expensive transformations**

Suppose a DataFrame requires:

- Reading multiple files.
- Joining several large datasets.
- Applying complex transformations.
- Performing expensive calculations.

If the resulting DataFrame is used multiple times, caching can save significant computation.

```
processed_df = (    customers    .join(orders, "customer_id")    .join(payments, "order_id")    .filter("payment_value > 1000"))processed_df.cache()processed_df.count()processed_df.groupBy("customer_city").count().show()processed_df.groupBy("payment_type").count().show()
```

The expensive upstream computation can be reused.

**Situation 3: Iterative machine learning**

In iterative algorithms, the same dataset may be accessed repeatedly across many iterations.

For example, K-Means repeatedly calculates distances between data points and cluster centroids. Caching the input dataset can avoid repeatedly reading and preparing the same input.

**Situation 4: Interactive analysis**

When performing multiple analyses on the same cleaned DataFrame, caching can make repeated queries faster.

For example:

```
clean_df = raw_df.dropna().cache()clean_df.show()clean_df.describe().show()clean_df.groupBy("city").count().show()clean_df.groupBy("department").avg("salary").show()
```

## **7. When should caching NOT be used?**

Caching is not automatically beneficial. It consumes resources.

**1. When the DataFrame is used only once**

```
df.filter(df.salary > 30000).count()
```

There is no repeated computation to avoid. Caching would add unnecessary storage overhead.

**2. When the DataFrame is very large**

If the cached data is much larger than available memory, it can cause memory pressure and disk usage. This can reduce performance for other tasks.

**3. When the computation is very cheap**

If the DataFrame is created by a simple filter on a small dataset, recomputing it may be cheaper than storing and retrieving it.

**4. When the data changes**

A cached DataFrame represents previously computed results. If the underlying source changes, do not assume the cached result automatically reflects those changes. Cache invalidation and refresh behavior depend on the source and execution plan.

## **8. What is&#x20;**`unpersist()`**?**

When cached data is no longer needed, it should be removed from Spark's cache.

This is done using:

```
df.unpersist()
```

Example:

```
processed_df = df.filter(df.salary > 30000)processed_df.cache()processed_df.count()processed_df.show()# Remove cached data after finishing its useprocessed_df.unpersist()
```

You can also use:

```
processed_df.unpersist(blocking=True)
```

`blocking=True` makes the call wait for the removal operation to complete.

Why is this important?

Executors have limited memory. If cached data remains unused, it can occupy resources that other Spark operations need.

## **9. Complete execution example**

Consider a real-world scenario: an e-commerce dataset containing millions of orders.

We want to:

1. Read the order data.
2. Filter completed orders.
3. Calculate total revenue.
4. Calculate revenue by city.
5. Calculate revenue by payment type.

```
from pyspark import StorageLevelorders = spark.read.parquet("orders/")completed_orders = orders.filter(    orders.order_status == "delivered")# Store the computed DataFramecompleted_orders.persist(StorageLevel.MEMORY_AND_DISK)# First actiontotal_orders = completed_orders.count()# Second actiontotal_revenue = completed_orders.agg(    {"payment_value": "sum"}).show()# Third actioncompleted_orders.groupBy("customer_city").sum(    "payment_value").show()# Fourth actioncompleted_orders.groupBy("payment_type").sum(    "payment_value").show()# Remove cached datacompleted_orders.unpersist()
```

The first action calculates the filtered DataFrame and populates its cache as partitions are processed.

The subsequent actions can reuse those cached partitions. If a partition is missing, Spark can recompute it.

The final `unpersist()` releases the cached data.

## **10. How can we identify caching in Spark?**

Spark provides ways to inspect cached data.

**A. Check whether a DataFrame is cached**

```
completed_orders.is_cached
```

Returns `True` if the DataFrame is marked as cached.

**B. Check the Spark UI**

Open the Spark UI and look at the **Storage** tab.

You can see:

- Cached RDD/DataFrame information.
- Number of cached partitions.
- Memory used.
- Disk used.
- Storage level.

**C. Check execution plans**

```
completed_orders.explain("formatted")
```

The execution plan can show an `InMemoryTableScan` or related in-memory scan operators when Spark reuses cached DataFrame data.

This is a useful sign that Spark is reading from cached data rather than executing the full upstream plan again.

## **11. Final mental model**

| Term             | Meaning                                                              |
| ---------------- | -------------------------------------------------------------------- |
| Lazy evaluation  | Spark waits for an action before executing transformations.          |
| Cache            | Marks data for storage using the default storage level.              |
| Persist          | Marks data for storage with control over storage level.              |
| Storage level    | Defines whether cached partitions are kept in memory, disk, or both. |
| Cache population | Happens as an action computes the cached DataFrame.                  |
| Reuse            | Later computations can read cached partitions.                       |
| Unpersist        | Removes cached data when it is no longer needed.                     |

**Remember this distinction:**

- Transformations define *what Spark needs to calculate*.
- Actions trigger *the calculation*.
- Caching/persistence allow Spark to *save the calculated result for reuse*.
- Unpersist removes that saved result.

The most important point is that **caching is useful when the cost of storing and retrieving data is lower than the cost of repeatedly recomputing it.**