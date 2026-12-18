# **Apache Spark Architecture – Complete Detailed Explanation**

Apache Spark architecture is one of the most important concepts to understand when working as a Data Engineer. You need to understand not just what Driver, Executors, and Cluster Manager mean, but also **how they communicate, how resources are allocated, how data gets divided, how tasks execute, and what happens behind the scenes when you submit a Spark application.**



# **1. First, understand the overall architecture**

Before learning individual components, imagine a company has 2 GB of sales data.

The company wants to:

1. Read the sales data.
2. Remove duplicate records.
3. Filter unwanted records.
4. Group sales by region.
5. Calculate total revenue.
6. Store the processed result for analytics.

The dataset is large, so processing everything on one machine may be slow.

Instead, we use Apache Spark to distribute the processing across multiple machines.

This is called **distributed computing**.

### **What is a cluster?**

A cluster is simply a collection of multiple machines connected through a network that work together to process data.

For example:

```
                 SPARK CLUSTER
                       |
          +------------+------------+
          |            |            |
       Machine 1    Machine 2    Machine 3
          |            |            |
        CPU/RAM      CPU/RAM      CPU/RAM
          |            |            |
       Processes    Processes    Processes
```

Each machine contributes resources such as:

- CPU: Performs computations.
- RAM: Holds data and intermediate results.
- Network: Allows machines to communicate.
- Storage: May provide local or distributed storage.

Instead of one machine processing all 2 GB of data, multiple machines can process different portions simultaneously.

### **What are the main components?**

A Spark application primarily involves these components:

| Component       | Main responsibility                              |
| --------------- | ------------------------------------------------ |
| Driver          | Controls and coordinates the Spark application.  |
| Executors       | Perform actual data processing.                  |
| Cluster Manager | Allocates resources to applications.             |
| Worker Nodes    | Machines where executor processes run.           |
| Tasks           | Individual units of work performed by executors. |
| Partitions      | Divided portions of a dataset.                   |

One important distinction:

**Driver and Executors belong to Spark's application execution architecture. Cluster Manager is responsible for providing the resources on which they run.**

Let's understand each component in depth.

# **2. Physical machines, Nodes and Processes**

Before understanding Driver and Executors, you should understand what actually runs on the machines.

### **2.1 Physical machines**

A physical machine is an actual computer/server in the cluster.

For example:

```
Machine 1
---------
CPU: 16 cores
RAM: 64 GB

Machine 2
---------
CPU: 16 cores
RAM: 64 GB

Machine 3
---------
CPU: 16 cores
RAM: 64 GB
```

These machines are connected through a network.

Each machine provides computing resources to the Spark cluster.

### **2.2 What is a Node?**

In distributed computing, a node is an individual machine participating in a cluster.

For example:

- Machine 1 = Node 1
- Machine 2 = Node 2
- Machine 3 = Node 3

The terms machine and node are often used interchangeably in this context.

You might encounter:

- Driver Node
- Worker Node
- Master Node

These names describe different roles that machines can perform.

### **2.3 What is a Process?**

A process is a running instance of a program.

Think about your laptop.

You might simultaneously run:

- Chrome
- VS Code
- Spotify
- PostgreSQL
- Python

Each running application has one or more processes.

Similarly, when Spark runs on a cluster, different processes execute on different machines.

The two most important Spark application processes are:

1. Driver Process
2. Executor Process

Both are generally JVM-based processes in traditional Spark deployments.

**Important:** A process is not the same as a machine.

One physical machine can run multiple processes, and it can even run multiple executor processes belonging to different Spark applications.

# **3. Worker Nodes**

A worker node is a machine that provides resources for running Spark executor processes.

Consider this architecture:

```
                 SPARK CLUSTER
                       |
          +------------+------------+
          |                         |
       Worker 1                  Worker 2
          |                         |
     CPU + RAM                 CPU + RAM
          |                         |
     Executor 1                Executor 2
```

Worker nodes are responsible for providing the environment where the actual distributed computation happens.

For example:

Suppose Worker 1 has:

- 8 CPU cores.
- 32 GB RAM.

Worker 2 has:

- 8 CPU cores.
- 32 GB RAM.

The Spark application can request a portion of these resources.

It doesn't automatically get the entire machine.

Resources must be allocated according to the application's configuration and cluster availability.

### **Can one worker have multiple executors?**

Yes.

Suppose Worker 1 has 8 CPU cores.

Your Spark application requests:

- 4 CPU cores per executor.
- 8 GB RAM per executor.

Then, based on CPU availability, Worker 1 can accommodate two such executors, assuming sufficient memory and no other resource constraints.

```
              WORKER NODE 1
              8 CPU CORES
              32 GB RAM

          +-------------------+
          |                   |
     Executor 1          Executor 2
     4 CPU cores         4 CPU cores
     8 GB RAM            8 GB RAM
          |                   |
          +-------------------+
```

Notice that the worker machine has more RAM than the executors have collectively requested. The remaining resources can be used by other processes or applications.

### **Remember**

- Worker Node = Machine.
- Executor = Process running on a machine.
- Multiple executors can run on one worker.
- Multiple Spark applications can share a cluster.

# **4. Executor – The actual processing component**

This is one of the most important components in Spark architecture.

An executor is a process that runs on a worker node and performs the actual computation assigned by the Driver.

Think of the Driver as a manager and Executors as workers.

The Driver decides what work needs to happen.

Executors perform that work.

### **What exactly does an Executor do?**

An executor has several responsibilities:

**1. Execute tasks**

Executors receive tasks from the Driver and process their assigned data partitions.

For example:

- Executor 1 processes Partition 1.
- Executor 2 processes Partition 2.
- Executor 3 processes Partition 3.

**2. Store intermediate data**

During processing, Spark may cache or persist intermediate datasets in executor memory or on disk.

This is useful when the same data needs to be reused.

**3. Communicate with other Executors**

During operations such as joins and aggregations, executors may exchange data through the network.

This is particularly important during shuffle operations, which we'll discuss later.

**4. Report task status**

Executors communicate with the Driver about task completion, failures and other execution information.

### **How is an Executor configured?**

An executor is allocated resources such as:

- Number of CPU cores.
- Amount of memory.
- Additional overhead memory.

For example:

```
Executor 1
-----------
CPU Cores: 4
Memory: 8 GB

Executor 2
-----------
CPU Cores: 4
Memory: 8 GB

Executor 3
-----------
CPU Cores: 4
Memory: 8 GB
```

Each executor is an independent process.

### **Why does an Executor need CPU cores?**

Because Spark needs to execute tasks in parallel.

Each available executor CPU core can generally execute one Spark task at a time.

For example:

If an executor has 4 cores:

```
Executor 1
--------------------------------
Core 1  -> Task 1
Core 2  -> Task 2
Core 3  -> Task 3
Core 4  -> Task 4
--------------------------------
Total concurrent task capacity = 4
```

This is why executor cores are important when calculating parallel processing capacity.

We'll calculate the complete cluster capacity later.

# **5. Driver – The brain of Spark**

Now imagine you have four executors running on different worker machines.

Who tells them what to do?

Who decides which task should run?

Who monitors their progress?

Who handles the application's execution?

The answer is the **Driver**.

The Driver is the central coordinating process of a Spark application.

It runs the application's main program and coordinates the execution of work across the executors.

### **What exactly does the Driver do?**

Let's understand its responsibilities.

**1. Runs the main application**

When you execute a Spark application, the Driver starts the application and executes the main program.

For example:

```
from pyspark.sql import SparkSessionspark = SparkSession.builder \    .appName("SalesProcessing") \    .getOrCreate()df = spark.read.csv(    "sales.csv",    header=True,    inferSchema=True)result = df.groupBy("region").sum("sales")result.show()
```

The Driver manages the execution of this application.

**2. Builds the execution plan**

The Driver analyzes the operations you've written and creates execution plans.

It determines how Spark should execute those operations.

**3. Divides work into tasks**

Spark divides the work into smaller tasks based on the execution stages and data partitions.

**4. Schedules tasks**

The Driver decides which available executor should execute a task.

**5. Tracks execution**

It monitors the status of tasks and receives updates from executors.

**6. Handles failures**

When a task fails, the Driver can schedule it again, depending on the failure and retry policies.

### **Driver vs Executor**

| Driver                      | Executor                         |
| --------------------------- | -------------------------------- |
| Coordinates the application | Performs actual computation      |
| Runs the main program       | Executes assigned tasks          |
| Creates execution plans     | Executes tasks from those plans  |
| Schedules tasks             | Processes data partitions        |
| Tracks task progress        | Reports task progress            |
| Usually one per application | Usually multiple per application |

An important concept:

**One Spark application normally has one active Driver and can have multiple Executors.**

The Driver is not responsible for reading and processing every row of a huge dataset itself. Executors perform the distributed data processing.

# **6. Cluster Manager – Who allocates resources?**

Now we understand that:

- Driver coordinates the application.
- Executors perform the computation.
- Worker nodes provide CPU and RAM.

But one important question remains.

Suppose 10 different teams submit 10 Spark applications to the same cluster.

Each application requests executors and memory.

Who decides which application gets how many resources?

Who knows which machines have free CPU and RAM?

Who prevents applications from simply taking all available resources?

This is the responsibility of the **Cluster Manager**.

A Cluster Manager manages and allocates cluster resources to different Spark applications.

### **Example**

Imagine your cluster contains three worker machines.

```
              SPARK CLUSTER
                    |
       +------------+------------+
       |            |            |
    Worker 1     Worker 2     Worker 3
     16 cores     16 cores     16 cores
     64 GB        64 GB        64 GB
```

Now two applications arrive.

**Application A:**

Requests:

- 4 executors.
- 4 CPU cores per executor.
- 8 GB memory per executor.

**Application B:**

Requests:

- 2 executors.
- 4 CPU cores per executor.
- 16 GB memory per executor.

The Cluster Manager checks available resources and decides where these resources can be allocated.

```
              CLUSTER MANAGER
                     |
             Checks availability
                     |
          +----------+----------+
          |                     |
     Application A         Application B
      4 Executors            2 Executors
          |                     |
          +----------+----------+
                     |
              Worker Nodes
```

The Cluster Manager is responsible for resource allocation, not the execution of individual Spark tasks.

This distinction is extremely important:

- Cluster Manager decides where application resources are allocated.
- Driver decides which executor should execute which task.

These are two different responsibilities.

### **6.1 Different Cluster Managers supported by Spark**

Spark can run using different cluster management systems.

| Cluster Manager  | Purpose                                             |
| ---------------- | --------------------------------------------------- |
| Spark Standalone | Spark's own built-in cluster manager.               |
| Hadoop YARN      | Uses Hadoop's resource management infrastructure.   |
| Kubernetes       | Uses Kubernetes to manage containers and resources. |

The Driver and Executor concepts remain the same across these environments.

What changes is the mechanism used to allocate resources and launch processes.

For understanding the traditional architecture, let's use Hadoop YARN.

# **7. Hadoop YARN architecture with Spark**

YARN stands for **Yet Another Resource Negotiator**.

It is a resource management system in the Hadoop ecosystem.

Its responsibility is to manage resources across machines and allocate them to applications.

YARN has three important components:

1. Resource Manager
2. Node Manager
3. Application Master

Let's understand them individually.

## **7.1 Resource Manager**

The Resource Manager is the central resource management component of YARN.

It maintains information about the cluster's available resources and manages resource allocation between applications.

For example:

Suppose the cluster has:

```
Worker 1: 16 CPU cores, 64 GB RAM
Worker 2: 16 CPU cores, 64 GB RAM
Worker 3: 16 CPU cores, 64 GB RAM
```

The Resource Manager receives resource information from the Node Managers.

It uses this information to determine which resources can be allocated to incoming applications.

Its responsibilities include:

- Managing available cluster resources.
- Receiving application submissions.
- Allocating resources to applications.
- Managing resource allocation policies.
- Coordinating with Node Managers through the YARN architecture.

Think of it as the central resource allocation authority.

## **7.2 Node Manager**

The Node Manager is a background service running on each machine managed by YARN.

For example:

```
Worker 1                 Worker 2
   |                        |
Node Manager             Node Manager
   |                        |
Monitors local            Monitors local
resources                 resources
   |                        |
   +-----------+------------+
               |
        Resource Manager
```

Every Node Manager monitors its own machine.

It keeps track of things such as:

- Available CPU resources.
- Memory usage.
- Running containers.
- Container execution status.

It periodically communicates information to the Resource Manager.

The Resource Manager uses that information to understand the overall cluster's resource availability.

**Remember:** Resource Manager manages the cluster centrally; Node Manager manages and monitors its individual machine.

## **7.3 Application Master**

This is another important component.

Every YARN application has its own Application Master.

Think of the Application Master as the representative of a particular application inside the YARN cluster.

Its responsibilities include:

- Registering the application with the Resource Manager.
- Requesting resources for that application.
- Negotiating for containers.
- Coordinating the launch of application-specific processes.
- Monitoring the application's resource requirements.

For Spark running on YARN, the Application Master helps obtain resources for Spark executors.

### **What is a Container?**

A container is an allocation of resources on a particular machine where a process can run.

For example:

```
Container 1
-----------
CPU: 4 cores
Memory: 8 GB

Container 2
-----------
CPU: 4 cores
Memory: 8 GB
```

A container is not necessarily a physical machine.

It is a resource allocation managed by YARN.

An executor process can run inside a container.

In YARN cluster deployment mode, the Driver also runs in the initial application container alongside the Application Master functionality.

### **Understand the relationship**

```
                 YARN CLUSTER
                       |
               RESOURCE MANAGER
                       |
          +------------+------------+
          |                         |
      NODE MANAGER              NODE MANAGER
          |                         |
      Worker 1                  Worker 2
          |                         |
      Containers                Containers
          |                         |
     Application A             Application A
     Executors                 Executors
```

Each application has its own application-specific coordination and resource allocation.

The Resource Manager is shared across applications.

# **8. Deployment Modes – Client Mode vs Cluster Mode**

This is an extremely important interview topic.

When submitting a Spark application to a YARN cluster, you can choose between two deployment modes:

1. Client Mode
2. Cluster Mode

The biggest difference is **where the Driver process runs**.

Let's understand this with an example.

Suppose you have a laptop and a remote Hadoop cluster.

You submit a Spark application from your laptop.

Your laptop is called the client machine because it is submitting the application.

## **8.1 Client Mode**

In client mode, the Driver runs on the client machine itself.

For example:

```
          YOUR LAPTOP
          (Client Host)
                |
           Driver Process
                |
                | Network
                |
         HADOOP YARN CLUSTER
                |
          Resource Manager
                |
         +------+------+
         |             |
      Worker 1      Worker 2
         |             |
      Executor 1    Executor 2
```

Here:

- You submit the Spark application from your laptop.
- The Driver starts on your laptop.
- YARN allocates resources for the executors.
- Executors run on the worker machines.
- The Driver communicates with the executors remotely.

### **What happens if you shut down your laptop?**

Suppose your Spark job is processing 100 GB of data.

Your laptop contains the Driver process.

Now imagine you shut down your laptop while the application is running.

The Driver disappears.

Since the Driver is responsible for coordinating the application, the application cannot continue normally and will fail.

This is one of the disadvantages of client mode.

## **8.2 Cluster Mode**

In cluster mode, the Driver runs inside the cluster instead of on your client machine.

For example:

```
           YOUR LAPTOP
           (Client Host)
                 |
          Submit Spark Job
                 |
                 v
          HADOOP YARN CLUSTER
                 |
          Resource Manager
                 |
                 v
          Application Container
                 |
          Application Master
                 |
             Driver
                 |
          +------+------+
          |             |
       Worker 2      Worker 3
          |             |
       Executor 1    Executor 2
```

Here:

- You submit the application from your laptop.
- YARN starts the application container.
- The Driver runs inside the cluster in the YARN cluster deployment.
- The Application Master coordinates resource requests.
- Executors are launched on available worker machines.
- The Driver coordinates the execution.

### **What happens if you shut down your laptop?**

The application has already been submitted and the Driver is running inside the cluster.

Therefore, shutting down your laptop does not by itself terminate the running Spark application.

The application can continue until completion or failure.

### **Difference between Client and Cluster Mode**

| Feature              | Client Mode                   | Cluster Mode                                 |
| -------------------- | ----------------------------- | -------------------------------------------- |
| Driver location      | Client machine                | Cluster                                      |
| Executors            | Cluster                       | Cluster                                      |
| Driver communication | Remote to executors           | Internal cluster communication               |
| Client shutdown      | Can cause application failure | Does not normally affect running application |
| Common use           | Interactive development       | Production batch applications                |

**Interview point:** The location of the Driver is the primary difference between client and cluster deployment modes.

# **9. Complete Spark Application Startup – Step by Step**

Now let's connect everything.

Imagine you have written a PySpark application and submitted it to a Hadoop YARN cluster using cluster mode.

What happens internally?

Let's follow the complete execution sequence.

### **Step 1: Cluster services are already running**

Before submitting your application, the YARN infrastructure is already running.

```
             RESOURCE MANAGER
                    |
          +---------+---------+
          |                   |
      NODE MANAGER         NODE MANAGER
       Worker 1             Worker 2
          |                   |
     Monitors resources   Monitors resources
```

Resource Manager and Node Managers are long-running cluster services.

They do not start from scratch for every Spark job.

### **Step 2: Submit the Spark application**

You submit your application using a command such as:

```
spark-submit \
  --master yarn \
  --deploy-mode cluster \
  sales_processing.py
```

This tells Spark to use YARN and cluster deployment mode.

### **Step 3: YARN creates the initial application container**

The Resource Manager receives the application submission.

It identifies an appropriate machine and asks its Node Manager to launch the initial container for the application.

### **Step 4: Application Master and Driver start**

In YARN cluster mode, the Spark Application Master functionality and Driver run within the application container.

The Driver starts the application's main program.

At this point, the application has its central coordinator.

However, executors may not yet be running.

### **Step 5: Driver requests executor resources**

The application needs executors to process data.

The application-specific YARN coordination requests resources from the Resource Manager.

For example:

```
Application requirements:

Executors: 4
CPU per executor: 2 cores
Memory per executor: 8 GB
```

The Resource Manager checks availability.

### **Step 6: YARN allocates containers**

Once resources are allocated, the Application Master coordinates with the respective Node Managers to launch containers.

Each container provides the required resources for an executor process.

### **Step 7: Executors start**

```
                DRIVER
                   |
          +--------+--------+
          |        |        |
       Executor Executor Executor
          1        2        3
```

The executors start on worker machines and register with the Driver.

The Driver now knows which executors are available for its application.

### **Step 8: Driver schedules tasks**

The Driver analyzes the application's operations, prepares execution plans and schedules tasks.

Executors receive their assigned tasks.

### **Step 9: Distributed processing happens**

Executors read their respective data partitions, process the records and exchange data when required.

### **Step 10: Output is written**

The executors write the resulting data to the target storage.

For example:

- Amazon S3.
- Azure Data Lake Storage.
- HDFS.
- Data warehouse storage.

### **Step 11: Application finishes**

After successful completion:

- The Driver finishes the application.
- Executors are stopped.
- Application-specific containers are released.
- Resources become available for other applications.

The Resource Manager and Node Managers continue running because they serve other applications too.

# **10. Partitions – How Spark divides data**

Now we reach one of the most important concepts in distributed processing.

We know:

- Executors perform processing.
- CPU cores provide parallel execution capacity.
- Tasks perform individual units of work.

But how does Spark decide what portion of data each task should process?

This is where **Partitions** come into the picture.

A partition is a logical division of a dataset.

Instead of processing a huge dataset as one single unit, Spark divides it into smaller portions.

### **Example: 2 GB sales dataset**

Imagine you have a sales CSV file of 2 GB.

For understanding the concept, suppose the input is divided into 16 equally sized partitions.

```
Original Sales Dataset
       2 GB
        |
        |
   +----+----+----+----+
   |    |    |    |    |
   P1   P2   P3   P4  ...
   |    |    |    |
 128  128  128  128 MB
```

Each partition represents a portion of the original dataset.

Spark can process these partitions independently when the operation allows it.

### **How many partitions?**

Using the simplified example:

\\[ \text{Number of partitions} = \frac{\text{Total data size}}{\text{Partition size}} \\]

\\[ =\frac{2048\text{ MB}}{128\text{ MB}}=16 \\]

Therefore, we have 16 partitions.

**Important clarification:** The 128 MB figure is an illustrative assumption used in the supplied tutorial, not a universal default partition size for every Spark application. Actual partition counts depend on the data source, file layout, split configuration, Spark settings and transformations.

For example, reading a CSV file, reading Parquet files, and reading data from a database can produce different partitioning behavior.

Also, a Spark partition is not necessarily the same thing as an HDFS block.

They are related concepts, but they are not identical.

# **11. Tasks – How Spark actually processes partitions**

Now let's understand the relationship between Partitions, Tasks, Executors and CPU cores.

A task is the smallest individual unit of work scheduled by Spark for execution.

For a given stage, Spark generally creates one task for each partition that needs to be processed in that stage.

For example:

```
Dataset
   |
   +---- Partition 1
   +---- Partition 2
   +---- Partition 3
   +---- Partition 4
```

Spark can create:

```
Partition 1 -> Task 1
Partition 2 -> Task 2
Partition 3 -> Task 3
Partition 4 -> Task 4
```

Each task processes its assigned partition.

### **11.1 What is a Task doing?**

Imagine your dataset contains:

| Customer | Country | Sales |
| -------- | ------- | ----- |
| A        | India   | 1000  |
| B        | USA     | 2000  |
| C        | India   | 1500  |
| D        | UK      | 3000  |

You write:

```
df.filter(df.sales > 1000)
```

Spark distributes the work across partitions.

Each task applies the filter to its own partition.

One task doesn't need to process the entire dataset.

It processes its assigned partition.

### **11.2 Relationship between CPU cores and Tasks**

An executor with two CPU cores can generally execute two Spark tasks concurrently.

```
Executor 1
---------------------------
CPU Core 1 -> Task 1
CPU Core 2 -> Task 2
---------------------------
```

When Task 1 completes, another waiting task can use Core 1.

This is how Spark schedules multiple tasks using a limited number of CPU cores.

### **11.3 Calculate parallel processing capacity**

The general formula is:

\\[ \text{Task Slots} = \text{Number of Executors} \times \text{Cores per Executor} \\]

Suppose:

- Number of executors = 4.
- Cores per executor = 2.

\\[ 4 \times 2 = 8 \\]

8 concurrent task slots

This means the application can generally run eight CPU-bound tasks concurrently, assuming all executors are available and no other constraints interfere.

### **11.4 Example: 12 partitions and 8 slots**

Suppose:

- Total partitions = 12.
- Total task slots = 8.

Initially:

```
             8 AVAILABLE SLOTS

Executor 1          Executor 2
+---------+         +---------+
| Task 1  |         | Task 3  |
| Task 2  |         | Task 4  |
+---------+         +---------+

Executor 3          Executor 4
+---------+         +---------+
| Task 5  |         | Task 7  |
| Task 6  |         | Task 8  |
+---------+         +---------+

Waiting:
Task 9
Task 10
Task 11
Task 12
```

Eight tasks start executing.

The remaining four wait for available slots.

When a task completes:

- Its CPU slot becomes free.
- Another waiting task gets scheduled.
- Processing continues.

Therefore, all 12 tasks don't need to execute simultaneously.

**Remember these four relationships:**

| Concept   | Meaning                                  |
| --------- | ---------------------------------------- |
| Partition | Portion of a dataset                     |
| Task      | Work performed on a partition in a stage |
| CPU core  | Provides processing capacity             |
| Executor  | Process that runs tasks                  |

One executor can execute multiple tasks concurrently when it has multiple available cores.

# **12. How does data reach the Executors?**

This is another important question.

Suppose your sales CSV file is stored in external storage.

How does Spark distribute that data to the executors?

Does the Driver read all 2 GB and send it to every executor?

No.

This is a very important distinction.

The Driver coordinates the execution, but it does not normally collect and distribute the entire input dataset itself.

### **Actual process**

```
             DRIVER
                |
       Sends task instructions
                |
       +--------+--------+
       |        |        |
   Executor  Executor  Executor
       1        2        3
       |        |        |
       v        v        v
    Reads    Reads    Reads
    P1       P2       P3
       |        |        |
       +--------+--------+
                |
         Distributed Output
```

The Driver communicates information such as:

- What operation must be performed.
- Where the input data is located.
- Which partition must be processed.
- What execution logic should be applied.

Executors then read their assigned partitions from the relevant data source.

For example, if your data is stored in S3, the executors can read the relevant data directly from S3.

If the data is stored in HDFS, executors can read the relevant blocks from HDFS.

This is one of the central principles of distributed computing:

**Move computation close to the data rather than unnecessarily moving all data to one central machine.**

# **13. Shuffle – Why data moves between Executors**

Now let's understand something important that happens during operations like grouping and joining.

Consider this dataset:

| Customer | Country | Sales |
| -------- | ------- | ----- |
| A        | India   | 1000  |
| B        | USA     | 2000  |
| C        | India   | 1500  |
| D        | USA     | 500   |
| E        | India   | 3000  |
| F        | UK      | 2500  |

Suppose the data is distributed across three executors.

```
Executor 1:
India - 1000
USA   - 2000

Executor 2:
India - 1500
UK    - 2500

Executor 3:
USA   - 500
India - 3000
```

Now you execute:

```
df.groupBy("country").sum("sales")
```

What should the result look like?

| Country | Total Sales |
| ------- | ----------- |
| India   | 5500        |
| USA     | 2500        |
| UK      | 2500        |

But there is a problem.

India's records are distributed across three executors.

USA's records are distributed across two executors.

To calculate the final result, Spark must bring the relevant records or intermediate aggregates together.

This requires data exchange between executors.

This is called a **Shuffle**.

### **What happens during Shuffle?**

```
       BEFORE SHUFFLE

    Executor 1     Executor 2     Executor 3
       India          India          USA
       USA            UK             India
                      USA

                 |
                 |
             SHUFFLE
                 |
                 v

       AFTER SHUFFLE

       Executor 1     Executor 2     Executor 3
          India          USA            UK
          India          USA            UK
```

The diagram illustrates grouping by key. In practice, Spark uses partitioning and shuffle mechanisms to send records to the appropriate destination partitions.

### **Why is Shuffle expensive?**

Because it can involve:

1. Serialization of data.
2. Writing intermediate data.
3. Network transfer between machines.
4. Reading shuffled data.
5. Sorting or aggregation, depending on the operation.
6. Additional memory and disk usage.

This is why unnecessary shuffles can slow down Spark applications.

Operations that commonly cause shuffles include:

- `groupBy()`
- `groupByKey()`
- `distinct()`
- `repartition()`
- Many joins.
- Some sorting operations.

Not every join or aggregation has exactly the same shuffle behavior. Spark can sometimes optimize operations using broadcast joins, local aggregation, partitioning information and other techniques.

### **Important terminology**

**Shuffle means redistributing data across partitions, potentially across executors and machines, to support an operation that requires related data to come together.**

# **14. Writing the output – How Spark saves processed data**

Suppose all processing is complete.

Your application has calculated total sales by country.

Now the result needs to be stored somewhere.

For example:

```
result.write \    .mode("overwrite") \    .parquet("s3://company-data/processed/sales/")
```

What happens?

Executors perform the writing work for their respective output partitions.

```
             DRIVER
                |
          Schedules tasks
                |
       +--------+--------+
       |        |        |
   Executor  Executor  Executor
       1        2        3
       |        |        |
   Writes    Writes    Writes
       |        |        |
       +--------+--------+
                |
                v
          S3 / HDFS / ADLS
                |
          Output files
```

Because writing happens in parallel, the output commonly contains multiple part files.

For example:

```
sales/
   part-00000.parquet
   part-00001.parquet
   part-00002.parquet
   part-00003.parquet
```

The exact number of output files depends on the output partitioning and writing configuration.

You do not automatically get one single output file.

### **Why multiple files?**

Because different tasks can write different output partitions concurrently.

This supports distributed processing and avoids forcing all output through one machine.

# **15. What happens when multiple Spark applications run together?**

Imagine your company has:

- Application A: Sales processing.
- Application B: Customer analytics.
- Application C: Product analytics.

All three applications use the same cluster.

```
                  YARN
             RESOURCE MANAGER
                    |
          +---------+---------+
          |         |         |
       App A      App B     App C
          |         |         |
       Driver     Driver    Driver
          |         |         |
       Executors Executors Executors
          |         |         |
          +---------+---------+
                    |
              Worker Nodes
```

Each Spark application has its own:

- Driver.
- Spark execution context.
- Executors.
- Tasks and jobs.

Each application requests resources independently.

The shared Cluster Manager allocates resources across them according to its scheduling policies and available capacity.

For example, Application A might get four executors while Application B gets two.

The applications do not share one common Driver.

They have separate execution coordination.

This is why a Cluster Manager is important in a shared environment.

# **16. Internal Spark Architecture – What happens inside the Driver?**

So far, we've understood the cluster-level architecture.

But there is another layer that you should understand.

We know that the Driver:

- Creates execution plans.
- Divides work into tasks.
- Schedules tasks.
- Monitors execution.

But does the Driver itself perform all these responsibilities through one single component?

No. Spark has several internal components that work together.

Let's look at the internal architecture.

```
                 SPARK APPLICATION
                        |
                        v
                    DRIVER
                        |
                  SparkSession
                        |
                   SparkContext
                        |
              +---------+----------+
              |                    |
         DAGScheduler         Other Driver
              |               Components
              |
         TaskScheduler
              |
        Scheduler Backend
              |
       Executor Processes
              |
          Task Execution
```

Let's understand the important components.

## **16.1 SparkSession**

SparkSession is the main entry point for working with Spark SQL, DataFrames and Datasets.

When you write:

```
from pyspark.sql import SparkSessionspark = SparkSession.builder \    .appName("SalesProcessing") \    .getOrCreate()
```

You create or obtain a SparkSession.

It provides access to Spark functionality such as:

- Reading data.
- Creating DataFrames.
- Executing SQL queries.
- Managing configurations.
- Working with catalogs.
- Accessing the underlying SparkContext.

Think of SparkSession as the main interface through which you interact with Spark.

## **16.2 SparkContext**

SparkContext is the lower-level connection between your application and Spark's execution environment.

It coordinates the execution infrastructure.

Its responsibilities include:

- Connecting the application to the cluster.
- Communicating with the cluster's scheduling infrastructure.
- Requesting and managing executors through the deployment environment.
- Coordinating task execution.
- Providing access to lower-level Spark functionality.

In modern PySpark applications, you generally work through SparkSession rather than manually creating SparkContext.

You can access it using:

```
sc = spark.sparkContext
```

### **SparkSession vs SparkContext**

| SparkSession                             | SparkContext                                                |
| ---------------------------------------- | ----------------------------------------------------------- |
| Higher-level entry point                 | Lower-level Spark execution entry point                     |
| Used extensively with DataFrames and SQL | Used for lower-level Spark functionality                    |
| Provides access to SparkContext          | Connects the application with Spark's execution environment |

Remember:

SparkSession is not a replacement for the Driver. It is an interface provided within the Driver application.

## **16.3 DAG Scheduler**

This is a very important component.

DAG stands for **Directed Acyclic Graph**.

Let's first understand what a DAG means.

- Directed: Operations have a particular direction or execution order.
- Acyclic: The dependency graph does not contain a cycle.
- Graph: A collection of operations connected through dependencies.

Imagine you write:

```
df = spark.read.parquet("sales.parquet")filtered = df.filter(df.sales > 1000)grouped = filtered.groupBy("region").sum("sales")grouped.show()
```

There are multiple operations:

1. Read data.
2. Filter records.
3. Group records.
4. Calculate totals.
5. Display the result.

Spark needs to understand how these operations depend on one another.

A simplified DAG looks like this:

```
       Read Sales Data
              |
              v
       Filter Sales > 1000
              |
              v
       Group By Region
              |
              v
       Calculate Total
              |
              v
          Display
```

This represents the dependency flow, not necessarily the exact physical execution plan.

The DAG Scheduler is responsible for:

- Building stages from the job's dependency structure.
- Identifying shuffle boundaries.
- Managing stage dependencies.
- Submitting stages for execution.
- Handling stage-level failures and resubmission.

The DAG Scheduler is one of the most important internal components that converts a Spark job into executable stages.

## **16.4 Task Scheduler**

Once the DAG Scheduler has divided a job into stages, the tasks belonging to a stage need to be scheduled.

This is where the Task Scheduler comes in.

Its responsibilities include:

- Scheduling tasks across available executors.
- Considering available task slots.
- Considering data locality.
- Handling task-level retries.
- Tracking task execution status.

For example:

```
             DAG Scheduler
                   |
              Stage 1
                   |
           +-------+-------+
           |       |       |
         Task 1  Task 2  Task 3
           |       |       |
           +-------+-------+
                   |
             Task Scheduler
                   |
           +-------+-------+
           |       |       |
        Executor Executor Executor
           1       2       3
```

### **DAG Scheduler vs Task Scheduler**

| DAG Scheduler                  | Task Scheduler                      |
| ------------------------------ | ----------------------------------- |
| Divides jobs into stages       | Schedules individual tasks          |
| Understands stage dependencies | Assigns tasks to executors          |
| Identifies shuffle boundaries  | Manages task-level execution        |
| Coordinates stage execution    | Handles task scheduling and retries |

This distinction is important for interviews.

## **16.5 Scheduler Backend**

The Scheduler Backend connects Spark's task scheduling mechanism with the available executors.

It helps Spark communicate with the underlying execution resources and manage executor availability.

For example:

```
DAG Scheduler
      |
Task Scheduler
      |
Scheduler Backend
      |
Executor Processes
```

The exact implementation depends on the deployment environment.

For example, Spark Standalone, YARN and Kubernetes have different mechanisms for launching and managing executors.

# **17. Jobs, Stages and Tasks – The three execution levels**

You will hear these three words constantly when working with Spark:

- Job
- Stage
- Task

They are related, but they are not the same.

Let's understand them using an example.

```
df = spark.read.parquet("sales.parquet")result = (    df.filter(df.sales > 1000)      .groupBy("region")      .sum("sales"))result.show()
```

### **17.1 What is a Job?**

A Job is a unit of execution triggered by an action.

Examples of actions include:

```
df.show()df.count()df.collect()df.write.parquet("output")
```

When an action requires computation, Spark submits a job.

For example:

```
df.count()
```

This triggers a Spark job to calculate the number of records.

A transformation alone generally does not trigger immediate execution in the normal DataFrame execution model.

For example:

```
df.filter(df.sales > 1000)
```

This defines a transformation but does not normally execute the complete computation immediately.

This is called lazy evaluation.

### **17.2 What is a Stage?**

A Stage is a group of tasks that can be executed together without crossing a shuffle dependency boundary.

The DAG Scheduler divides a job into stages.

Consider:

```
df.filter(df.sales > 1000) \  .groupBy("region") \  .sum("sales")
```

Filtering can generally be performed independently on each input partition.

However, grouping by region may require data to be shuffled across partitions.

A simplified stage representation:

```
              SPARK JOB
                  |
                  v
               STAGE 1
          Read + Filter Data
                  |
                  v
                SHUFFLE
                  |
                  v
               STAGE 2
          Group + Aggregate
                  |
                  v
               RESULT
```

The shuffle creates a stage boundary in this example.

### **17.3 What is a Task?**

A task is the smallest execution unit scheduled within a stage.

Suppose Stage 1 has four input partitions.

Spark may create four tasks:

```
                 STAGE 1
                    |
          +---------+---------+
          |         |         |
        Task 1    Task 2    Task 3
                    |
                  Task 4
```

Each task processes its corresponding partition.

The next stage will have its own set of tasks based on the number of output partitions after the shuffle.

### **Complete relationship**

```
               SPARK APPLICATION
                       |
                    JOB 1
                       |
              +--------+--------+
              |                 |
            STAGE 1           STAGE 2
              |                 |
          +---+---+         +---+---+
          |   |   |         |   |   |
          T1  T2  T3        T1  T2  T3
              |
           SHUFFLE
```

A Spark application can contain multiple jobs.

A job can contain multiple stages.

A stage can contain multiple tasks.

**Important interview distinction:**

| Term        | Meaning                                          |
| ----------- | ------------------------------------------------ |
| Application | Complete submitted Spark program                 |
| Job         | Execution triggered by an action                 |
| Stage       | Group of tasks separated by shuffle dependencies |
| Task        | Work performed on one partition within a stage   |

# **18. Narrow and Wide Transformations – Why stages are created**

To understand why Spark creates different stages, you need to understand two types of dependencies.

1. Narrow Dependency
2. Wide Dependency

## **18.1 Narrow Dependency**

A narrow dependency occurs when a child partition depends on a limited number of parent partitions, without requiring a general shuffle across the cluster.

Example:

```
df.filter(df.sales > 1000)
```

Suppose the original DataFrame has four partitions.

```
Parent Partitions       Child Partitions

       P1  ------------> P1
       P2  ------------> P2
       P3  ------------> P3
       P4  ------------> P4
```

Each child partition can be processed from its corresponding parent partition.

The data does not need to be redistributed across the entire cluster.

Examples:

- `filter()`
- `select()`
- `map()`
- `withColumn()` in typical row-wise expressions.

Narrow transformations are generally more efficient because they avoid expensive shuffle operations.

## **18.2 Wide Dependency**

A wide dependency occurs when a child partition depends on data from multiple parent partitions.

Example:

```
df.groupBy("country").sum("sales")
```

Suppose India records exist in multiple partitions.

Spark must redistribute records so that the same grouping keys reach the appropriate output partitions.

```
Parent Partitions

    P1       P2       P3
     |        |        |
     +--------+--------+
              |
           SHUFFLE
              |
       +------+------+
       |             |
   Output P1      Output P2
```

Examples:

- `groupBy()`
- `distinct()`
- `repartition()`
- Many joins.

### **Why is this important?**

Narrow operations can often be pipelined together within the same stage.

Wide operations introduce shuffle dependencies, which normally require stage boundaries.

Remember:

**Shuffle is the major reason Spark divides execution into multiple stages.**

# **19. Block Manager – Where does Spark manage intermediate data?**

Now let's understand another technical component.

You already know that executors perform computation.

But what happens when executors need to store intermediate results?

What happens when we cache a DataFrame?

What happens when shuffle data needs to be stored temporarily?

This is where the **Block Manager** comes into the picture.

The Block Manager is responsible for managing data blocks within Spark processes.

Executors use Block Manager functionality to manage different kinds of stored data.

Examples include:

- Cached RDD partitions.
- Persisted data.
- Broadcast variables.
- Shuffle-related intermediate blocks.
- Other internal data blocks.

### **Simple example**

Suppose you execute:

```
df.cache()
```

Then:

```
df.count()
```

Spark evaluates the DataFrame and caches its partitions as they are computed.

The Block Manager helps manage the stored cached blocks on the executors.

```
             DRIVER
                |
                |
          EXECUTOR 1
                |
           Block Manager
                |
        +-------+-------+
        |               |
      Block 1         Block 2
        |               |
     Cached data    Cached data
```

Each executor manages its own local blocks.

The Driver also has Block Manager-related functionality, and executors can communicate with one another to fetch blocks when needed.

### **Why is Block Manager important?**

Imagine an iterative machine learning algorithm that needs to reuse the same dataset multiple times.

Without caching, Spark may need to recompute the data repeatedly.

With caching, Spark can reuse previously computed partitions when they remain available.

This can improve performance significantly.

However, caching consumes resources, especially memory, so it should be used when reuse justifies the cost.

# **20. Heartbeat – How does the Driver know executors are alive?**

Imagine you have five executors running on different worker machines.

The Driver must know whether these executors are still alive and communicating.

But how does it know?

It cannot physically inspect every machine.

Spark uses a mechanism called a **Heartbeat**.

A heartbeat is a periodic communication message sent by an executor to the Driver to indicate that it is alive.

### **Example**

```
             DRIVER
                |
       +--------+--------+
       |        |        |
   Executor  Executor  Executor
       1        2        3
       |        |        |
   Heartbeat Heartbeat Heartbeat
       |        |        |
       +--------+--------+
                |
        Driver monitors status
```

Executors periodically send heartbeat messages.

These messages help the Driver monitor executor availability and execution-related information.

### **What happens if an Executor stops sending heartbeats?**

Imagine Executor 2 crashes because its machine runs out of memory.

```
Executor 1 -> Heartbeat received
Executor 2 -> No heartbeat
Executor 3 -> Heartbeat received
```

The Driver can detect that Executor 2 may be unavailable after the relevant timeout and failure-detection mechanisms take effect.

It can then respond to the executor loss.

For example:

- Mark the executor as lost.
- Reschedule affected tasks where possible.
- Recompute lost intermediate data when required.
- Obtain replacement resources if the deployment environment allows it.

**Remember:** Heartbeats help detect executor liveness. They are not the same as task completion messages.

# **21. Failure Handling – What happens when something goes wrong?**

Distributed systems must expect failures.

A machine can crash.

A process can stop.

A task can fail.

Network communication can be interrupted.

Spark provides mechanisms to recover from many execution failures.

Let's understand common situations.

### **Situation 1: A Task fails**

Suppose a stage has four tasks.

```
Task 1 -> SUCCESS
Task 2 -> SUCCESS
Task 3 -> FAILED
Task 4 -> SUCCESS
```

Spark can retry the failed task.

If it succeeds on retry, the stage can continue.

### **Situation 2: An Executor crashes**

Suppose Executor 2 crashes.

The tasks running on that executor may fail.

Spark can reschedule those tasks on other available executors, provided the required resources are available.

If cached data or shuffle data was stored on the lost executor, Spark may need to recompute or regenerate that data.

### **Situation 3: A Worker Node crashes**

Suppose Worker 2 suddenly becomes unavailable.

All processes running on that machine can be affected.

The Driver and cluster management infrastructure can detect the failure and handle affected tasks and executors according to the deployment environment.

### **What is Lineage?**

Lineage is the record of how a dataset was derived from earlier datasets and transformations.

For example:

```
Original Dataset
       |
       v
     Filter
       |
       v
     Map
       |
       v
   Aggregation
       |
       v
   Final Dataset
```

If a lost partition can be reconstructed from its source data and transformation dependencies, Spark can recompute it.

This is one of the important recovery mechanisms associated with RDDs and Spark's execution model.

### **Important distinction**

- Task retry: Attempts the failed task again.
- Executor recovery: Replaces or works around a lost executor.
- Lineage: Helps reconstruct lost data.
- Stage retry: Re-executes a stage when its required output becomes unavailable.

Not every failure is recoverable. For example, losing the Driver can cause the entire application to fail.

# **22. Speculative Execution – What if one task is extremely slow?**

This is another useful interview topic.

Imagine a stage has 100 tasks.

99 tasks finish within 10 seconds.

But one task is still running after 60 seconds.

Why?

Maybe the machine running that task is unusually slow.

Maybe the task is affected by resource contention.

Maybe it is experiencing an unusually slow disk or network operation.

This is called a straggler task when it runs significantly slower than comparable tasks.

Spark has a mechanism called **Speculative Execution**.

### **How does it work?**

When speculative execution is enabled, Spark can identify unusually slow-running tasks and launch duplicate attempts of those tasks on other available executors.

Example:

```
                 STAGE 1

Task 1  -> Executor 1 -> Completed
Task 2  -> Executor 2 -> Completed
Task 3  -> Executor 3 -> Still running slowly
Task 4  -> Executor 4 -> Completed
```

Spark may launch another attempt of Task 3:

```
Task 3 - Original attempt -> Executor 3
Task 3 - Duplicate attempt -> Executor 1
```

Whichever successful attempt finishes first is accepted.

The unnecessary duplicate attempt is then stopped.

### **Why is this useful?**

It helps reduce the impact of slow machines or unusually slow tasks.

But remember:

Speculative execution does not solve every performance problem.

It does not automatically fix:

- Poor partitioning.
- Data skew.
- Insufficient resources.
- Inefficient transformations.
- Slow external data sources.

It also consumes additional resources because duplicate work is being performed.

# **23. Memory Management – How Executors use memory**

Executors need memory to process data.

But they don't use all available memory for one purpose.

Spark manages execution and storage memory through its memory management system.

Let's understand the two major categories.

### **23.1 Execution Memory**

Execution memory is used during computations.

For example:

- Sort operations.
- Hash aggregations.
- Joins.
- Shuffle processing.

Suppose you're performing:

```
df.groupBy("country").sum("sales")
```

Spark may need memory for intermediate aggregation structures and shuffle processing.

That is where execution memory is important.

### **23.2 Storage Memory**

Storage memory is used for cached or persisted data.

For example:

```
df.persist()
```

When Spark persists the DataFrame, its computed partitions may be stored in memory or on disk, depending on the selected storage level and available resources.

### **Relationship**

```
             EXECUTOR MEMORY
                    |
           +--------+--------+
           |                 |
     Execution Memory   Storage Memory
           |                 |
       Computation        Cached Data
       Aggregation        Persisted RDDs
       Sorting            Cached Blocks
       Joins
```

In modern Spark's unified memory management, execution and storage memory can share a common region, with borrowing rules and limits. They are not always two completely fixed, independent memory pools.

### **What happens when memory is insufficient?**

Depending on the operation and storage level:

- Cached data may be evicted.
- Intermediate data may spill to disk.
- Garbage collection may become expensive.
- The executor may encounter an out-of-memory failure.

This is why proper executor memory configuration and partition sizing matter.

# **24. Complete Spark Architecture – End-to-End Flow**

Now let's connect everything into one architecture.

This is the complete conceptual picture, combining the cluster-level architecture from your supplied tutorial with the internal Spark execution components explained above.

```
                  USER / CLIENT
                       |
                       |
                 spark-submit
                       |
                       v
              CLUSTER MANAGER (YARN)
                       |
                RESOURCE MANAGER
                       |
              Allocates application
                  resources
                       |
                       v
                NODE MANAGER
                       |
                Initial Container
                       |
              APPLICATION MASTER
                       |
                    DRIVER
                       |
                 SparkSession
                       |
                 SparkContext
                       |
                  DAG Scheduler
                       |
                Creates Stages
                       |
                 Task Scheduler
                       |
                Schedules Tasks
                       |
          +------------+------------+
          |            |            |
          v            v            v
       WORKER 1     WORKER 2     WORKER 3
          |            |            |
       Executor 1   Executor 2   Executor 3
          |            |            |
       Task 1       Task 2       Task 3
       Task 4       Task 5       Task 6
          |            |            |
          +------------+------------+
                       |
                 Data Processing
                       |
                  Shuffle
                       |
                Further Stages
                       |
                 Final Output
                       |
                 S3 / HDFS /
                ADLS / Warehouse
```

This diagram represents YARN cluster deployment. Other deployment environments have different resource allocation mechanisms.

## **Complete execution in 15 steps**

Let's imagine you're processing a large sales dataset.

| Step | What happens                                                       |
| ---- | ------------------------------------------------------------------ |
| 1    | You write a Spark application.                                     |
| 2    | You submit it using `spark-submit`.                                |
| 3    | The Cluster Manager receives the application request.              |
| 4    | YARN creates the initial application container.                    |
| 5    | Application Master and Driver start in cluster mode.               |
| 6    | The Driver initializes SparkContext and the execution environment. |
| 7    | The application obtains executor resources.                        |
| 8    | Executors start on worker machines and register with the Driver.   |
| 9    | The Driver prepares the execution plan.                            |
| 10   | DAG Scheduler divides jobs into stages.                            |
| 11   | Task Scheduler schedules tasks on executors.                       |
| 12   | Executors read their respective partitions and process data.       |
| 13   | Shuffle happens when operations require data redistribution.       |
| 14   | Executors write output to external storage.                        |
| 15   | The application finishes and its resources are released.           |

# **25. Important differences you must remember**

These are the concepts that are commonly confused when learning Spark architecture.

| Concepts                         | Actual difference                                                                                  |
| -------------------------------- | -------------------------------------------------------------------------------------------------- |
| Cluster vs Node                  | Cluster is a collection of machines; Node is an individual machine.                                |
| Node vs Process                  | Node is a machine; process is a running program.                                                   |
| Worker vs Executor               | Worker is a machine; Executor is a process.                                                        |
| Driver vs Cluster Manager        | Driver coordinates one Spark application; Cluster Manager allocates cluster resources.             |
| Resource Manager vs Node Manager | Resource Manager manages cluster-wide resources; Node Manager manages its individual machine.      |
| Application Master vs Driver     | Application Master coordinates a YARN application's resources; Driver coordinates Spark execution. |
| Partition vs Task                | Partition is a data division; Task is the computation performed on a partition within a stage.     |
| Task vs Stage                    | Task is an individual execution unit; Stage is a group of tasks.                                   |
| Stage vs Job                     | A job contains one or more stages.                                                                 |
| Narrow vs Wide                   | Narrow avoids general data redistribution; Wide requires data from multiple parent partitions.     |
| Shuffle vs Partition             | Partition divides data; Shuffle redistributes data across partitions.                              |
| Heartbeat vs Task Status         | Heartbeat helps monitor liveness; task status reports task execution progress.                     |
| Execution vs Storage Memory      | Execution memory supports computation; storage memory supports cached and persisted data.          |

# **26. Important corrections and practical understanding**

There are a few simplified statements in the supplied tutorial that you should understand more precisely before applying them in production.

**1. Is the default Spark partition size always 128 MB?**

No. The tutorial uses 128 MB as an example. Spark does not have one universal 128 MB partition size that applies to every input source and workload.

For example, file splitting, Parquet row groups, database input partitioning and shuffle partition settings all influence partition counts.

**2. Is one CPU core always equal to one task?**

For normal Spark task scheduling, one executor core generally provides capacity to run one task concurrently. However, actual execution also depends on available resources, task type and runtime behavior.

**3. Does the Driver send data to Executors?**

The Driver sends execution instructions and task information. Executors normally read their assigned data from the original data source themselves. The Driver does not collect the entire input dataset and distribute it.

**4. Is Application Master the same as Driver?**

No. They have different responsibilities.

In YARN cluster mode, the Spark Driver runs within the Application Master container. In client mode, the Driver runs on the client machine while the Application Master runs inside the cluster.

**5. Does Spark always process everything in RAM?**

No. Spark uses memory efficiently, but it can also use disk for intermediate data, shuffle files and memory spills. Spark's in-memory capabilities do not mean the entire dataset must fit in RAM.

# **27. Important interview questions**

Try to explain these without looking at the notes.

1. What is Apache Spark architecture?
2. What is the difference between a Driver and an Executor?
3. What is a Cluster Manager, and why do we need it?
4. What is the difference between a Worker Node and an Executor?
5. What are Resource Manager and Node Manager in YARN?
6. What is an Application Master?
7. What is a YARN container?
8. What is the difference between Client Mode and Cluster Mode?
9. Why does shutting down the client machine affect Client Mode?
10. What is a partition?
11. What is a task?
12. How do you calculate the number of concurrent task slots?
13. What happens if you have 12 partitions but only 8 task slots?
14. How does data reach the executors?
15. What is a shuffle, and why is it expensive?
16. What are Job, Stage and Task?
17. What is the responsibility of DAG Scheduler?
18. What is the responsibility of Task Scheduler?
19. What is Block Manager?
20. What is a heartbeat?
21. How does Spark handle executor failure?
22. What is lineage?
23. What is speculative execution?
24. What is the difference between execution memory and storage memory?
25. What happens after a Spark application completes?

# **28. Final mental model – Remember Spark architecture permanently**

If you remember only one explanation, remember this:

Think of a company with a large data processing requirement.

- **Cluster Manager:** Allocates computing resources to applications.
- **Resource Manager:** Manages resources centrally in YARN.
- **Node Manager:** Monitors individual machines in YARN.
- **Application Master:** Represents and coordinates a YARN application.
- **Driver:** Acts as the brain of a Spark application.
- **SparkContext:** Connects the application with Spark's execution infrastructure.
- **DAG Scheduler:** Divides jobs into stages.
- **Task Scheduler:** Schedules tasks on available executors.
- **Worker Node:** Provides the machine and computing resources.
- **Executor:** Performs the actual distributed computation.
- **Partition:** Represents a portion of the dataset.
- **Task:** Processes an assigned partition within a stage.
- **Shuffle:** Redistributes data between partitions.
- **Block Manager:** Manages stored data blocks.
- **Heartbeat:** Helps monitor executor availability.
- **Lineage:** Helps reconstruct lost data through recomputation.

The complete architecture can be understood through three major responsibilities:

1. **Resource management:** Getting the machines and resources required to run the application.
2. **Execution management:** Dividing the work into jobs, stages and tasks and scheduling it.
3. **Distributed processing:** Reading, processing, exchanging and writing data across executors.

