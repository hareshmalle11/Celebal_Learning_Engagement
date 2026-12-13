# **HDFS (Hadoop Distributed File System) – Complete Conceptual Explanation**

Before understanding HDFS, remember the problem we discussed earlier:

A single computer struggles to store and process extremely large datasets because of limitations in storage, RAM, CPU, and I/O.

Distributed computing solves the processing problem by using multiple computers.

But now another question arises:

**If we have multiple computers, where do we store the data, and how do we manage it across those computers?**

For example, imagine an organization has 100 TB of data.

Instead of storing everything on one computer, we want to distribute that data across multiple machines.

But this creates new challenges:

- How do we divide large files?
- Where is each portion stored?
- How do we locate a particular portion?
- What happens if a machine storing data crashes?
- How do we make sure data is not lost?
- How do we manage thousands of machines?

This is the problem HDFS was designed to solve.

## **1. What is Hadoop?**

HADOOP FUNDAMENTALS

[What is Apache Hadoop and use cases of Apache Hadoop ? - DevOpsSchool.com](https://images.openai.com/static-rsc-4/bdAYsB1aI_3DoC__q6ZZACOI-Sk1MfyD5kI_8pDt3eQ0noj8AqSnaEV5UhGL4Vs0nS_FT0QU7aRxKLKPNqYZ-jMskz0nB5GM6FKYSjEjCIOm95ynjofvdi4_D97IyQYK2C2BZy_VNViESfU-yWraS3cXMo28Uqjn5UYFdZu65Zs?purpose=inline)

Hadoop is an open-source framework designed to store and process large datasets across multiple computers.

Instead of depending on one powerful machine, Hadoop uses a cluster of machines that work together.

Hadoop primarily introduced a way to handle two major requirements:

1. **Distributed Storage:** Store very large datasets across multiple machines.
2. **Distributed Processing:** Process those datasets using multiple machines.

Hadoop has four major components:

| Component     | Responsibility                 |
| ------------- | ------------------------------ |
| HDFS          | Distributed storage            |
| YARN          | Resource and job management    |
| MapReduce     | Distributed data processing    |
| Hadoop Common | Shared libraries and utilities |

Let's understand each component, starting with HDFS.

## **2. What is HDFS?**

HDFS stands for Hadoop Distributed File System.

It is a distributed file system designed to store very large files across multiple machines.

The important point is that HDFS makes multiple machines appear like one large storage system to the user.

For example:

Imagine you have a Hadoop cluster containing five machines.

Each machine has 2 TB of storage.

**Hadoop storage cluster**

**Data Node 1**

# **2 TB**

Local storage

**Data Node 2**

# **2 TB**

Local storage

**Data Node 3**

# **2 TB**

Local storage

**Data Node 4**

# **2 TB**

Local storage

**Combined physical storage: 8 TB**

Illustrative example; actual usable capacity depends on replication and overhead.

Instead of manually managing files on each computer, HDFS manages the distribution.

You can store a large file in HDFS, and HDFS takes care of dividing it into blocks and distributing those blocks across the cluster.

You don't need to know which physical machine contains every portion of the file when accessing it through HDFS.

This is the main idea.

### **Why was HDFS introduced?**

Traditional file systems were generally designed around storage attached to individual computers.

When data became extremely large, storing everything on one machine created limitations.

HDFS addresses these challenges through:

- Distributed storage.
- Large file handling.
- Data replication.
- Failure detection.
- Automatic recovery mechanisms.
- High-throughput data access.

One important design principle:

**HDFS is optimized for high-throughput access to large datasets, rather than extremely low-latency access to individual records.**

For example, reading a 500 GB dataset for analytics is a suitable use case.

Using HDFS like a traditional database to retrieve one customer's record in a few milliseconds is not its primary purpose.

# **3. HDFS Architecture**

This is one of the most important concepts.

HDFS follows a master-worker architecture.

It has two major types of components:

1. NameNode
2. DataNode

There is also a Secondary NameNode, which we will discuss separately.



### **A. NameNode**

The NameNode is the central manager of the HDFS file system.

Think of it as the manager who knows where everything is stored.

Suppose you have a file called:

`customer_transactions.csv`

This file is divided into several blocks and stored across different DataNodes.

The NameNode maintains information such as:

- Which files exist in HDFS.
- Which directories exist.
- File permissions.
- File ownership.
- Which blocks belong to which files.
- Which DataNodes contain each block.
- File metadata.

**Important: The NameNode generally does not store the actual file contents.**

It stores metadata about the files and their blocks.

For example:

Imagine the file is divided into three blocks:

| File                      | Block   | Stored on |
| ------------------------- | ------- | --------- |
| customer_transactions.csv | Block 1 | DN1, DN2  |
| customer_transactions.csv | Block 2 | DN2, DN3  |
| customer_transactions.csv | Block 3 | DN1, DN3  |

The NameNode maintains the mapping.

If a client wants to read this file, the NameNode tells the client where the required blocks are located.

Think of the NameNode as a library catalogue.

The catalogue tells you where a book is located, but it does not contain the actual book.

### **B. DataNode**

DataNodes are the machines that physically store the actual data blocks.

For example:

- DataNode 1 stores Block 1 and Block 3.
- DataNode 2 stores Block 1 and Block 2.
- DataNode 3 stores Block 2 and Block 3.

Their responsibilities include:

1. Storing data blocks.
2. Reading blocks when clients request them.
3. Writing new blocks.
4. Creating replicas when instructed.
5. Reporting their status to the NameNode.
6. Sending information about the blocks they store.

The NameNode manages metadata, while DataNodes store actual data.

This distinction is extremely important.

### **C. Secondary NameNode**

This is one of the most misunderstood Hadoop components.

Despite its name, the Secondary NameNode is not simply a backup NameNode.

Its primary responsibility is to help the NameNode manage its metadata efficiently by periodically merging:

- FsImage
- EditLog

Let's understand these terms.

**FsImage:**

FsImage is a checkpoint containing a snapshot of the HDFS file system's metadata.

For example, it contains information about:

- Files.
- Directories.
- Permissions.
- File-to-block mappings.

**EditLog:**

EditLog records changes made to the file system metadata.

For example:

- Creating a file.
- Deleting a file.
- Renaming a directory.
- Changing permissions.

Imagine the NameNode starts with an FsImage.

Over time, many metadata changes happen, and they are recorded in the EditLog.

If the EditLog continuously grows, it becomes inefficient to replay all the changes during recovery.

The Secondary NameNode periodically obtains the FsImage and EditLog, merges them, and creates a new checkpoint.

This reduces the amount of EditLog that needs to be replayed during recovery.

**Remember: Secondary NameNode is not the same as Standby NameNode.**

In modern Hadoop high-availability configurations, a Standby NameNode can take over when the Active NameNode fails.

The Secondary NameNode does not automatically take over that role.

# **4. HDFS Blocks**

Now let's understand the most important storage concept in HDFS.

A block is a fixed-size portion of a file.

Instead of storing a very large file as one single unit, HDFS divides it into smaller blocks.

For example:

Suppose you have a 500 MB file.

Assume the HDFS block size is 128 MB.

The file is divided as follows:

| Block     | Size       |
| --------- | ---------- |
| Block 1   | 128 MB     |
| Block 2   | 128 MB     |
| Block 3   | 128 MB     |
| Block 4   | 116 MB     |
| **Total** | **500 MB** |

The last block can be smaller than the configured block size.

These blocks are distributed across different DataNodes.

### **Why does HDFS use blocks?**

There are several reasons.

**1. Large file distribution**

A 500 GB file does not need to be stored on one machine.

Its blocks can be distributed across multiple machines.

**2. Parallel processing**

Different machines can read and process different blocks simultaneously.

For example:

- Worker 1 processes Block 1.
- Worker 2 processes Block 2.
- Worker 3 processes Block 3.
- Worker 4 processes Block 4.

**3. Fault tolerance**

If a machine storing one block fails, another replica of that block may be available on a different machine.

**4. Efficient storage management**

HDFS can manage large files through individual blocks rather than treating each large file as one indivisible storage unit.

### **Is an HDFS block the same as a disk block?**

No.

An HDFS block is a logical storage unit managed by HDFS.

A physical disk has its own storage blocks and sectors.

The two are different levels of storage management.

### **Can multiple files share one HDFS block?**

Normally, each file has its own sequence of blocks. HDFS does not combine unrelated files into one shared block just because there is unused space.

# **5. Replication in HDFS**

Now imagine something happens.

A DataNode containing Block 1 suddenly crashes.

What happens to the data?

If that was the only copy of Block 1, the data would be lost.

HDFS addresses this problem using replication.

Replication means maintaining multiple copies of the same data block across different DataNodes.

Let's understand with an example.

Suppose you upload a file, and HDFS divides it into three blocks:

- Block 1
- Block 2
- Block 3

Assume the replication factor is 3.

This means HDFS tries to maintain three copies of every block.

**Example: Replication factor = 3**

**Block 1**

DataNode 1

Copy 1

DataNode 2

Copy 1

DataNode 3

Copy 1

**Block 2**

DataNode 1

Copy 2

DataNode 2

Copy 2

DataNode 3

Copy 2

Illustrative layout only. In a real cluster, different blocks have different replica placements.

For every block, HDFS maintains the required number of replicas across the cluster.

The default replication factor in traditional HDFS configurations is commonly 3, although it can be configured differently.

### **Why do we need replication?**

Imagine DataNode 1 crashes.

It contains a copy of Block 1.

But other DataNodes still contain copies of Block 1.

The data remains available.

The NameNode detects the missing DataNode and identifies which blocks have fewer replicas than required.

It can arrange for additional replicas to be created from the remaining copies.

This process is called re-replication.

### **Does replication mean the entire file is copied three times?**

Conceptually, every block has three copies when the replication factor is 3.

For a 100 GB file:

- Original logical data = 100 GB.
- Replication factor = 3.
- Approximate physical storage required = 300 GB.

This excludes metadata and other storage overhead.

### **Does HDFS put all replicas on the same machine?**

No. That would defeat the purpose of replication.

HDFS uses replica placement policies to distribute copies across different machines and, where configured, different racks.

# **6. Rack Awareness**

Now let's understand something important about how HDFS distributes replicas.

Imagine a data center contains 10 machines.

All 10 machines are divided into two racks:

- Rack 1 contains DataNodes 1–5.
- Rack 2 contains DataNodes 6–10.

What happens if an entire rack loses power?

If all three copies of a block are stored in Rack 1, all three copies could become unavailable simultaneously.

To reduce this risk, HDFS uses a concept called rack awareness.

Rack awareness means HDFS understands the network topology of the cluster and uses that information when placing replicas.

For example, with a replication factor of 3, a common default placement policy for a write originating outside the cluster is:

- First replica on one DataNode.
- Second replica on a different DataNode in a different rack.
- Third replica on another DataNode in that second rack.

This provides protection against individual machine failures and certain rack-level failures.

**Why not put all replicas on different racks?**

Because cross-rack network communication can be more expensive.

HDFS balances fault tolerance and network efficiency.

# **7. How Does HDFS Actually Write a File?**

Let's understand the complete writing process.

Imagine you want to upload:

`transactions.csv`

The file is 300 MB.

Assume:

- Block size = 128 MB.
- Replication factor = 3.

HDFS divides the file into:

- Block 1 = 128 MB.
- Block 2 = 128 MB.
- Block 3 = 44 MB.

Now what happens?

**Step 1: Client contacts the NameNode.**

The client requests permission to create the file.

The NameNode checks whether the file can be created, considering permissions and whether the path already exists.

**Step 2: NameNode selects DataNodes.**

The NameNode determines suitable DataNodes for storing the block replicas.

It considers factors such as:

- Available storage.
- DataNode health.
- Replication policy.
- Rack awareness.

**Step 3: Client sends the block to the first DataNode.**

The client does not send the entire file to the NameNode.

It sends the actual data directly to the selected DataNode.

**Step 4: DataNodes replicate the block.**

For a replication factor of 3, the data is transferred through a pipeline.

For example:

Client → DataNode 1 → DataNode 2 → DataNode 3.

Each DataNode stores its copy and forwards the data to the next DataNode in the pipeline.

**Step 5: Acknowledgements are returned.**

After the data is successfully written, acknowledgements travel back through the pipeline to the client.

**Step 6: The next block is written.**

The same process happens for the remaining blocks.

**Step 7: File is closed.**

The client closes the file, and the NameNode finalizes the file metadata.

This is the basic HDFS write workflow.

# **8. How Does HDFS Read a File?**

Now let's understand the reverse operation.

Suppose you want to read:

`transactions.csv`

**Step 1: Client contacts the NameNode.**

The client asks the NameNode for the locations of the file's blocks.

**Step 2: NameNode returns block locations.**

For example:

| Block   | Available DataNodes |
| ------- | ------------------- |
| Block 1 | DN1, DN2, DN3       |
| Block 2 | DN2, DN4, DN5       |
| Block 3 | DN1, DN3, DN5       |

**Step 3: Client selects a suitable DataNode.**

The client generally prefers a nearby replica to reduce network transfer.

**Step 4: Client reads directly from the DataNode.**

The actual data is transferred from the DataNode to the client.

The NameNode does not sit in the middle of the actual file-data transfer.

**Step 5: Client reads the remaining blocks.**

The client reads each block in sequence and reconstructs the original file.

Important distinction:

- NameNode provides block locations.
- DataNodes provide actual block contents.

# **9. How Does HDFS Detect Machine Failures?**

You might be wondering:

How does the NameNode know that a DataNode has crashed?

HDFS primarily uses two mechanisms:

### **A. Heartbeats**

DataNodes periodically send heartbeat messages to the NameNode.

A heartbeat basically tells the NameNode:

"I'm alive, I'm running, and I'm available."

If the NameNode stops receiving heartbeats from a DataNode for the configured timeout period, it marks that DataNode as dead.

The NameNode then checks which blocks have lost replicas and arranges re-replication when necessary.

### **B. Block Reports**

A DataNode periodically sends a block report to the NameNode.

A block report contains information about the blocks stored on that DataNode.

For example:

DataNode 1 reports:

- Block 1
- Block 3
- Block 5
- Block 8

The NameNode uses this information to maintain its understanding of the cluster's block locations.

**Difference:**

| Heartbeat                      | Block Report                |
| ------------------------------ | --------------------------- |
| Confirms DataNode availability | Reports stored blocks       |
| Sent periodically              | Sent periodically           |
| Helps detect failures          | Helps track block locations |

# **10. NameNode Failure and High Availability**

The NameNode is extremely important because it manages the file system metadata.

What happens if the NameNode itself crashes?

The actual data blocks may still exist on DataNodes, but clients cannot normally access the file system through the failed NameNode.

This is why Hadoop supports High Availability (HA).

In an HA setup, we commonly have:

- Active NameNode.
- Standby NameNode.

The Active NameNode handles normal client operations.

The Standby NameNode maintains synchronized metadata and can take over if the Active NameNode fails.

Hadoop commonly uses shared edit-log mechanisms such as Quorum Journal Manager (QJM) to keep the NameNodes synchronized.

### **What is the difference between High Availability and Replication?**

This is an important distinction.

- Block replication protects actual data blocks against storage-node failures.
- NameNode High Availability protects the availability of the file-system management service against NameNode failure.

They solve different problems.

# **11. What Is HDFS Federation?**

As a cluster grows, the NameNode itself can become a scalability limitation because it manages file-system metadata.

HDFS Federation addresses this by allowing multiple independent NameNodes to manage separate namespaces while sharing the underlying DataNode cluster.

For example:

- NameNode 1 manages `/sales`.
- NameNode 2 manages `/customers`.
- NameNode 3 manages `/products`.

Each NameNode manages its own namespace and block pool.

The DataNodes can store blocks belonging to multiple block pools.

**Why is federation useful?**

It helps scale namespace management and reduces dependence on one NameNode managing the entire namespace.

Important: Federation is different from High Availability.

- Federation = Multiple independent namespaces and NameNodes.
- High Availability = Active and Standby NameNodes for one namespace.

# **12. What Are HDFS Safemode and Checkpointing?**

Two more concepts are worth understanding.

### **Safemode**

Safemode is a state in which the NameNode starts with restricted operations.

During startup, it waits for DataNodes to report their blocks and checks whether sufficient block replicas are available according to its safe-block criteria.

While in safemode, operations that modify the file system namespace or delete blocks are restricted.

Once the necessary conditions are satisfied, the NameNode leaves safemode.

Why?

Because the NameNode needs to establish a reliable view of the available blocks before normal operations begin.

### **Checkpointing**

Checkpointing is the process of periodically combining FsImage and EditLog to produce an updated metadata snapshot.

As discussed earlier:

- FsImage contains a metadata snapshot.
- EditLog contains subsequent metadata changes.
- Checkpointing combines them.

This prevents the EditLog from growing indefinitely and helps reduce metadata recovery time.

The Secondary NameNode or a configured checkpointing service can perform this work.

# **13. What Are HDFS Limitations?**

HDFS is powerful, but it is not suitable for every type of workload.

**1. Small files problem**

HDFS is designed for large files.

Imagine storing 10 million tiny files, each containing only 2 KB.

Each file requires metadata management by the NameNode.

The metadata overhead can become significant, even though the actual data is relatively small.

This is known as the small files problem.

**2. NameNode memory requirements**

The NameNode maintains file-system metadata in memory.

As the number of files and blocks increases, metadata memory requirements also increase.

**3. Not designed for low-latency access**

HDFS is optimized for high-throughput data processing.

It is not designed to behave like a low-latency database for individual record lookups.

**4. Replication consumes storage**

If the replication factor is 3, storing 100 GB of logical data requires approximately 300 GB of physical storage.

**5. Not ideal for frequent random modifications**

HDFS follows a write-once, read-many access pattern.

It supports operations such as appending and truncating under specific conditions, but it is not designed for frequent arbitrary in-place updates to existing files.

# **14. Hadoop Ecosystem – How Everything Connects**

Now that you understand HDFS, let's connect it with the rest of Hadoop.

Hadoop is not just HDFS.

It is an ecosystem of components that handle storage, processing, resource management, and other requirements.

## **Hadoop ecosystem**

**HDFS**

Distributed storage

**MapReduce**

Distributed processing

**YARN**

Resource management

**Hadoop Common**

Shared libraries and utilities

Let's understand the remaining components.

### **A. MapReduce**

MapReduce is Hadoop's distributed batch-processing programming model and execution framework.

It processes large datasets by dividing the work into two major logical phases:

**Map phase:**

Processes input records and generates intermediate key-value pairs.

**Reduce phase:**

Groups intermediate values by key and performs aggregation or other calculations.

Example:

You have a file containing sales transactions.

You want total sales by product.

Map:

```
Laptop → 50000
Phone  → 20000
Laptop → 30000
Phone  → 10000
```

Reduce:

```
Laptop → 80000
Phone  → 30000
```

MapReduce distributes the processing across the Hadoop cluster.

The framework handles task execution, intermediate data movement, and failure recovery.

### **B. YARN**

YARN stands for Yet Another Resource Negotiator.

It is responsible for managing cluster resources and scheduling applications.

Imagine you have 20 computers in your cluster.

Three different applications want to execute jobs simultaneously.

How does the system decide:

- Which application gets CPU resources?
- How much memory should each application receive?
- Which machine should run a task?
- When should resources be allocated or released?

YARN manages these requirements.

Important components:

| Component         | Responsibility                                            |
| ----------------- | --------------------------------------------------------- |
| ResourceManager   | Manages cluster-wide resources                            |
| NodeManager       | Manages resources and containers on an individual machine |
| ApplicationMaster | Manages the execution of a particular application         |
| Container         | Allocated resources used to execute application work      |

Think of YARN as a resource manager that decides how available cluster resources are allocated to applications.

### **C. Hadoop Common**

Hadoop Common provides shared Java libraries, utilities, configuration mechanisms, and other components required by Hadoop modules.

It acts as the common foundation used by the Hadoop ecosystem.

# **15. HDFS vs MapReduce vs YARN**

This is a question you should be able to answer clearly.

| Component     | What does it do?                             |
| ------------- | -------------------------------------------- |
| HDFS          | Stores data across multiple machines         |
| MapReduce     | Processes data across multiple machines      |
| YARN          | Manages resources and application scheduling |
| Hadoop Common | Provides shared utilities and libraries      |

Remember this simple example:

Imagine you have 1 TB of sales data.

1. HDFS stores the data across multiple machines.
2. YARN allocates the resources required for a processing application.
3. MapReduce processes the distributed data.
4. The final result is written back to HDFS.

**HDFS is storage. MapReduce is processing. YARN is resource management.**

