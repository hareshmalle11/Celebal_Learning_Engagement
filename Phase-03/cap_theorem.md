# **CAP Theorem, Batch Processing vs Streaming Processing**

These are two important concepts in Big Data and distributed systems. They help us understand two different things:

1. **CAP Theorem:** What happens when a distributed database experiences network failures, and how does it balance consistency and availability?
2. **Batch vs Streaming Processing:** How do we process large amounts of stored data versus continuously arriving data?

Let's understand both from the fundamentals, with practical examples.

# **Part 1: CAP Theorem**

## **1. Why do we need CAP Theorem?**

Before understanding CAP, let's understand how distributed databases work.

Imagine an e-commerce company has customers across India. It operates multiple servers to handle customer requests.

Instead of maintaining all data on one server, the company maintains multiple database nodes.

For example:

- Node A is located in Hyderabad.
- Node B is located in Mumbai.
- Node C is located in Delhi.

These nodes communicate through a network and maintain copies of data.

Why maintain multiple copies?

- To make data available from different locations.
- To handle more user requests.
- To improve reliability.
- To continue operating if a server fails.

Now imagine a customer updates their account balance on Node A.

The system must ensure that the other nodes receive that update.

For example:

Initially:

| Node   | Account balance |
| ------ | --------------- |
| Node A | ₹5,000          |
| Node B | ₹5,000          |
| Node C | ₹5,000          |

The customer deposits ₹2,000 through Node A.

After the update:

| Node   | Account balance |
| ------ | --------------- |
| Node A | ₹7,000          |
| Node B | ₹5,000          |
| Node C | ₹5,000          |

For a short period, the nodes have different values because the update has not reached every replica.

This is a replication problem.

Normally, the system communicates between nodes and synchronizes the data.

But what happens if the network connection between these nodes fails?

Now we reach the central idea behind CAP Theorem.

## **2. What is CAP Theorem?**

CAP Theorem states that a distributed data system cannot simultaneously guarantee all three of these properties during a network partition:

- Consistency (C)
- Availability (A)
- Partition Tolerance (P)

Let's understand each property carefully.

### **A. Consistency (C)**

In CAP Theorem, consistency means that every successful read receives the most recent successful write, or an error.

In simple words, all users should see the latest committed data rather than outdated data.

Example:

A bank account has ₹5,000.

A customer deposits ₹2,000.

The latest balance becomes ₹7,000.

Now another application requests the account balance from a different database node.

If the system guarantees strong consistency, that read must return ₹7,000 or fail. It must not return the outdated ₹5,000.

This is important in systems where incorrect or outdated information can cause serious problems.

Examples include:

- Banking transactions.
- Account balances.
- Inventory reservation.
- Financial transfers.

**Important:** CAP consistency is specifically about consistency across distributed replicas. It is not the same as ACID consistency in database transactions, although the concepts are related.

### **B. Availability (A)**

Availability means that every request received by a non-failed node gets a response.

The response does not necessarily have to contain the newest data.

Let's understand.

Imagine Node A becomes disconnected from Node B because of a network failure.

A customer sends a request to Node B.

Node B still has the old balance of ₹5,000.

If Node B continues responding with ₹5,000 instead of rejecting the request, the system is prioritizing availability over strong consistency for that request.

The user receives a response, but that response may be outdated.

This is the key idea:

**Availability prioritizes responding to requests even when the latest data cannot be guaranteed.**

### **C. Partition Tolerance (P)**

First, understand what a network partition is.

A network partition occurs when communication between some nodes in a distributed system is interrupted.

The machines themselves may still be running.

Their storage may be working.

Their CPUs may be working.

But they cannot communicate with each other.

Imagine:

**Distributed database with a network partition**

Group 1

**Node A**

Balance: ₹7,000

Group 2

**Node B**

Balance: ₹5,000

Network connection interrupted

The two nodes cannot communicate.

Now neither node can communicate with the other.

This is a network partition.

Partition tolerance means the system is designed to continue operating despite these communication failures.

In real distributed systems, network partitions are possible. We cannot simply assume that communication will always work.

That is why partition tolerance is essential for practical distributed systems.

## **3. Understanding the CAP Trade-off**

Now connect all three properties.

Imagine a distributed database has two nodes:

- Node A has ₹7,000.
- Node B has ₹5,000.

A network partition occurs.

A customer requests their account balance from Node B.

The system has two possible approaches.

### **Approach 1: Prioritize Consistency**

The system knows that Node B may have outdated data.

It cannot communicate with Node A to verify the latest value.

So it refuses the read or returns an error until it can safely provide a consistent result.

What happens?

- The system avoids returning potentially outdated information.
- Some requests cannot be served.
- Availability is sacrificed during the partition.

This is called a CP-oriented approach.

Consistency + Partition Tolerance

### **Approach 2: Prioritize Availability**

The system allows Node B to respond using the data it currently has.

It returns ₹5,000 even though the latest balance may be ₹7,000.

What happens?

- The user receives a response.
- The service continues operating.
- The response may be outdated.

This is called an AP-oriented approach.

Availability + Partition Tolerance

### **What about CA?**

CA means consistency and availability without tolerating network partitions.

For example, a system operating in an environment where network partitions are excluded from its assumptions may provide consistency and availability.

However, in a real distributed system where network partitions can happen, it cannot guarantee all three properties simultaneously during a partition.

This is the most important point about CAP:

**CAP does not mean a database permanently chooses only two properties. It means that when a network partition occurs, the system must make a trade-off between consistency and availability.**

## **4. CAP Example: Banking vs Social Media**

Let's compare two applications.

**Banking application**

Imagine a customer transfers ₹10,000 from Account A to Account B.

The system should not allow inconsistent balances to result in money being spent twice.

If a network partition prevents the system from safely confirming the transaction, it may reject or delay the operation.

Here, strong consistency is extremely important.

**Social media application**

Imagine a user changes their profile picture.

The update reaches one server, but another server has not received it yet.

For a short time:

- Some users see the new picture.
- Other users see the old picture.

This may be acceptable.

The application can continue serving users and synchronize the replicas later.

Here, temporary inconsistency may be acceptable in exchange for availability.

### **CP vs AP**

| Feature                        | CP-oriented system                      | AP-oriented system                         |
| ------------------------------ | --------------------------------------- | ------------------------------------------ |
| Main priority during partition | Consistency                             | Availability                               |
| Can reject requests?           | Yes                                     | Tries to respond                           |
| May return stale data?         | Avoids it for strongly consistent reads | Yes                                        |
| Typical use case               | Systems requiring strict correctness    | Systems tolerating temporary inconsistency |

These are simplified categories. Real databases offer different consistency levels and configuration options.

## **5. What Is Eventual Consistency?**

Eventual consistency is an important concept associated with distributed databases.

It means that if no new updates occur and communication is eventually restored, all replicas will eventually converge to the same value.

Let's understand.

Initially:

| Node | Balance |
| ---- | ------- |
| A    | ₹5,000  |
| B    | ₹5,000  |
| C    | ₹5,000  |

A customer updates the balance on Node A.

During a network issue:

| Node | Balance |
| ---- | ------- |
| A    | ₹7,000  |
| B    | ₹5,000  |
| C    | ₹5,000  |

After communication is restored and replication catches up:

| Node | Balance |
| ---- | ------- |
| A    | ₹7,000  |
| B    | ₹7,000  |
| C    | ₹7,000  |

Now all nodes have the same value.

This is eventual consistency.

It is useful when temporary differences between replicas are acceptable.

However, eventual consistency does not mean every system can blindly accept conflicting writes and automatically resolve every conflict correctly. The database needs an appropriate conflict-resolution strategy.

# **Part 2: Batch Processing vs Streaming Processing**

Now let's move to another important Big Data concept.

Imagine an e-commerce company generates millions of transactions every day.

It wants to:

- Calculate daily revenue.
- Identify popular products.
- Detect suspicious transactions.
- Monitor customer activity.
- Generate business reports.

The question is:

**Should we wait until all the data is collected and then process it, or should we process data continuously as it arrives?**

These are the two major processing approaches:

1. Batch Processing
2. Streaming Processing

## **6. What Is Batch Processing?**

Batch processing means collecting data over a period of time, grouping it into a batch, and processing that batch together.

Instead of processing every record immediately when it arrives, the system stores the incoming records and processes them later.

Let's take an e-commerce example.

An online shopping company receives transactions throughout the day.

| Time     | Transaction                     |
| -------- | ------------------------------- |
| 9:00 AM  | Customer A purchases a laptop   |
| 10:30 AM | Customer B purchases a phone    |
| 12:00 PM | Customer C purchases headphones |
| 2:00 PM  | Customer D purchases a tablet   |
| 5:00 PM  | Customer E purchases a laptop   |
| 11:00 PM | Customer F purchases a phone    |

The company wants to calculate total daily revenue.

Instead of calculating the report after every transaction, it collects all transactions throughout the day.

At midnight, it processes the complete day's data.

This is batch processing.

### **How does batch processing work?**

Let's understand the workflow.

**Step 1: Data Generation**

Applications generate data.

For example:

- Orders.
- Payments.
- Customer activities.
- Product information.

**Step 2: Data Collection**

The data is collected and stored in a storage system.

For example:

- HDFS.
- Amazon S3.
- Azure Data Lake Storage.
- Google Cloud Storage.

**Step 3: Batch Formation**

Data is grouped based on a particular time period or processing requirement.

Examples:

- Every hour.
- Every 6 hours.
- Every day.
- Every week.

**Step 4: Processing**

A processing engine reads the collected data and performs operations such as:

- Filtering.
- Cleaning.
- Transformation.
- Joining.
- Aggregation.
- Deduplication.

**Step 5: Output Generation**

The processed results are stored in a destination system.

For example:

- Data warehouse.
- Database.
- Reporting system.
- Analytics dashboard.

### **Example: Daily Revenue Calculation**

Suppose the company collects the following transactions.

| Transaction | Amount |
| ----------- | ------ |
| T1          | ₹1,000 |
| T2          | ₹2,000 |
| T3          | ₹3,000 |
| T4          | ₹1,500 |
| T5          | ₹2,500 |

At the end of the day, the batch processing system reads all five transactions.

\\[ \text{Total Revenue} = 1000+2000+3000+1500+2500 \\]

\\[ = ₹10,000 \\]

The system generates the daily revenue report.

The company does not need the answer immediately after every transaction, so batch processing is suitable.

## **7. Characteristics of Batch Processing**

**1. Large volumes of data**

Batch processing is suitable for processing large amounts of stored data together.

**2. Scheduled execution**

Jobs can execute at fixed intervals.

For example:

- Daily at midnight.
- Every 4 hours.
- Every Sunday.

**3. Higher processing latency**

The result is not necessarily available immediately after data arrives.

The system may wait until the next batch execution.

**4. Efficient large-scale processing**

A processing engine can optimize operations over large datasets.

**5. Suitable for historical analysis**

It is useful when analyzing data collected over days, months, or years.

### **Real-world use cases**

- Daily sales reports.
- Monthly financial reports.
- Customer purchase analysis.
- Data warehouse ETL pipelines.
- Historical log analysis.
- Monthly billing calculations.

### **Technologies used for batch processing**

| Technology       | Purpose                                 |
| ---------------- | --------------------------------------- |
| Hadoop MapReduce | Distributed batch processing            |
| Apache Spark     | Large-scale batch processing            |
| Apache Hive      | SQL-based batch analytics               |
| Apache Airflow   | Workflow orchestration                  |
| Databricks       | Data engineering and analytics platform |

Remember that Airflow is primarily an orchestration tool. It schedules and coordinates processing jobs; it is not itself the engine that processes the data.

## **8. What Is Streaming Processing?**

Streaming processing means continuously processing data as it arrives instead of waiting for a large collection of records to form a batch.

Let's take the same e-commerce example.

Customers are purchasing products throughout the day.

Instead of waiting until midnight, the system processes each incoming transaction continuously.

For example:

| Time    | Event                | Processing            |
| ------- | -------------------- | --------------------- |
| 9:00 AM | Laptop purchased     | Processed immediately |
| 9:05 AM | Phone purchased      | Processed immediately |
| 9:10 AM | Headphones purchased | Processed immediately |
| 9:15 AM | Tablet purchased     | Processed immediately |

The system updates its results as new events arrive.

For example:

At 9:00 AM:

Total revenue = ₹50,000.

At 9:05 AM:

New transaction = ₹20,000.

Updated revenue = ₹70,000.

At 9:10 AM:

New transaction = ₹5,000.

Updated revenue = ₹75,000.

The system keeps updating its results.

This is streaming processing.

### **How does streaming processing work?**

**Step 1: Data Generation**

Applications continuously generate events.

For example:

- Online payments.
- Website clicks.
- IoT sensor readings.
- Banking transactions.
- Application logs.

**Step 2: Event Collection**

Events are collected through streaming systems.

For example, Apache Kafka.

Kafka acts as a distributed event-streaming platform.

It receives events from producers and stores them in topics so that consumers can read and process them.

**Step 3: Continuous Processing**

A streaming processing engine continuously reads incoming events.

It can perform:

- Filtering.
- Transformation.
- Aggregation.
- Event detection.
- Window calculations.
- Joining streams with other data.

**Step 4: Output Generation**

The results are continuously updated and sent to:

- Dashboards.
- Databases.
- Alerting systems.
- Monitoring applications.
- Other downstream systems.

## **9. Understand Kafka and Streaming Processing Separately**

This distinction is important, especially for data engineering.

Many beginners think Kafka itself performs all the stream processing.

That is not exactly correct.

Kafka is primarily responsible for event streaming: receiving, storing, and distributing events.

A separate processing engine can consume those events and perform calculations.

For example:

**Event Producers**

Applications, payment systems, IoT devices

**Apache Kafka**

Collects and stores event streams in topics

**Stream Processing Engine**

Apache Flink / Spark Structured Streaming

Filters, aggregates and transforms events

**Live dashboards**

**Alerts**

For example:

1. A payment application generates a transaction event.
2. Kafka receives and stores that event.
3. A streaming engine reads the event.
4. The engine checks whether the transaction looks suspicious.
5. If necessary, it triggers an alert.

This is a typical streaming architecture.

## **10. Batch vs Streaming: Detailed Comparison**

| Feature          | Batch Processing                                | Streaming Processing                                 |
| ---------------- | ----------------------------------------------- | ---------------------------------------------------- |
| Processing style | Processes collected groups of data              | Processes continuously arriving events               |
| Data             | Stored historical data or accumulated records   | Continuously arriving events                         |
| Latency          | Usually minutes to hours, depending on schedule | Usually milliseconds to seconds, depending on system |
| Execution        | Scheduled or triggered                          | Long-running continuous execution                    |
| Output           | Periodic results                                | Frequently updated results                           |
| Data volume      | Often large datasets per run                    | Continuous event flow                                |
| Use cases        | Reports, historical analytics, ETL              | Fraud detection, live monitoring, alerts             |
| Examples         | Spark batch, MapReduce, Hive                    | Flink, Spark Structured Streaming                    |

The main distinction is not how much data is processed.

A streaming system can process enormous amounts of data.

The important difference is when and how data is processed.

Batch processing waits for a collection of data.

Streaming processing handles arriving events continuously.

# **11. What Is Micro-Batch Processing?**

There is one more concept you should understand.

Not every streaming system processes each event individually.

Some systems use micro-batch processing.

Micro-batch processing collects incoming events for a very short interval and processes them together.

For example:

- Collect events for 1 second.
- Process those events.
- Collect the next 1-second interval.
- Process again.

Instead of waiting 24 hours like a traditional daily batch job, the system processes small batches frequently.

Apache Spark Structured Streaming commonly uses micro-batch execution by default.

For example:

Suppose events arrive continuously:

| Time              | Events received |
| ----------------- | --------------- |
| 10:00:00–10:00:01 | 1,000           |
| 10:00:01–10:00:02 | 1,500           |
| 10:00:02–10:00:03 | 2,000           |

The engine processes these small groups as successive batches.

This creates a continuous-processing experience while using a micro-batch execution model.

### **Micro-batch vs True Record-at-a-time Processing**

Some streaming engines, such as Apache Flink, support continuous record-at-a-time processing.

This means events can be processed individually as they arrive, without waiting for a micro-batch interval.

However, actual end-to-end latency depends on the complete system, including event collection, processing, network communication, and output storage.

# **12. What Are Windows in Streaming?**

This is an important streaming concept.

In streaming systems, data keeps arriving continuously.

But sometimes we don't want to calculate a result for the entire history.

Instead, we want to calculate results over a particular time interval.

This is called windowing.

Imagine a company wants to calculate sales every five minutes.

Events continuously arrive:

| Event time | Transaction amount |
| ---------- | ------------------ |
| 10:01      | ₹100               |
| 10:02      | ₹200               |
| 10:03      | ₹300               |
| 10:04      | ₹400               |
| 10:05      | ₹500               |
| 10:06      | ₹600               |

We can calculate the total sales for each five-minute window.

First window:

10:00–10:05

\\[ 100+200+300+400+500=1500 \\]

Second window:

10:05–10:10

The system includes events belonging to that interval.

This is useful for monitoring:

- Sales per five minutes.
- Website visits per minute.
- Payments per hour.
- Sensor readings per ten seconds.

There are three commonly discussed window types.

### **A. Tumbling Window**

A tumbling window divides time into fixed-size, non-overlapping intervals.

Example: Five-minute windows.

- 10:00–10:05
- 10:05–10:10
- 10:10–10:15

Each event belongs to one window based on its timestamp and the window definition.

### **B. Sliding Window**

A sliding window moves at regular intervals, and consecutive windows can overlap.

Example:

Window duration = 5 minutes.

Slide interval = 1 minute.

The windows might be:

- 10:00–10:05
- 10:01–10:06
- 10:02–10:07
- 10:03–10:08

An event can belong to multiple windows.

This is useful when you want frequently updated rolling metrics.

### **C. Session Window**

A session window groups events based on periods of activity separated by inactivity.

Example:

A customer visits an online shopping website.

- 10:00: Opens the website.
- 10:02: Views a laptop.
- 10:04: Adds it to cart.
- 10:40: Returns to the website.
- 10:42: Makes a purchase.

If the configured inactivity gap is 10 minutes, the first three events belong to one session, and the later events belong to another.

This is useful for customer activity analysis.

# **13. Event Time vs Processing Time**

Another important streaming concept.

Imagine a customer makes a payment at 10:00 AM.

But because of network delays, the event reaches your streaming system at 10:03 AM.

Now there are two different timestamps.

**Event Time**

The actual time when the event happened.

In our example: 10:00 AM.

**Processing Time**

The time when the streaming system processes the event.

In our example: 10:03 AM.

Why does this distinction matter?

Suppose a company wants to calculate sales between 10:00 and 10:01.

A transaction that actually occurred at 10:00:30 should belong to that time window.

But it may arrive at 10:03.

If we use processing time, the transaction may be counted in the wrong window.

If we use event time, the system can assign it to the correct window.

This leads to another concept: late-arriving events.

### **Late-Arriving Events**

A late-arriving event is an event that reaches the processing system later than expected.

For example:

- Event happened at 10:00.
- Event arrived at 10:05.
- Its original event-time window was 10:00–10:01.

Streaming engines can handle late events using mechanisms such as watermarks.

### **What is a Watermark?**

A watermark is a mechanism that helps a streaming engine decide how far it believes event-time data has progressed and when it can consider a time window sufficiently complete.

For example, suppose the allowed lateness is approximately five minutes.

If the system's watermark has progressed beyond a window's end time plus the allowed delay, the system may stop accepting additional events for that window, depending on the engine and query configuration.

This is useful because distributed systems cannot always guarantee that events arrive in chronological order.

# **14. Real-World Example: Fraud Detection**

Let's connect all these concepts using an actual business scenario.

Imagine a bank processes millions of transactions.

A customer makes a transaction of ₹500.

A few seconds later, the same account makes another transaction of ₹2 lakh from a different country.

The bank wants to detect suspicious activity immediately.

### **Using Batch Processing**

The bank collects transactions throughout the day.

At midnight, it processes them and identifies suspicious activity.

Problem:

The suspicious transaction may have already been completed many hours earlier.

This is not ideal for immediate fraud prevention.

### **Using Streaming Processing**

The bank processes transaction events continuously.

Workflow:

1. Customer makes a transaction.
2. The transaction event is sent to Kafka.
3. A streaming engine consumes the event.
4. It examines the transaction amount, location, and recent activity.
5. It identifies suspicious patterns.
6. It sends an alert to the fraud detection system.

This can happen within seconds or less, depending on the system.

Streaming is more suitable when the business needs to react quickly.

However, the bank might still use batch processing to analyze historical transactions and improve its fraud detection models.

**Batch and streaming are not competitors. They are often used together.**

# **15. Can Batch and Streaming Work Together?**

Yes. In modern data engineering, organizations commonly use both.

Consider an e-commerce company.

It may use:

**Batch processing for:**

- Daily revenue reports.
- Monthly sales analysis.
- Customer segmentation.
- Historical transaction analysis.
- Machine learning model training.

**Streaming processing for:**

- Live sales dashboards.
- Real-time inventory updates.
- Fraud detection.
- Website activity monitoring.
- Immediate notifications.

For example, a company can use Kafka to collect transactions continuously and store the raw events in a data lake.

A streaming engine can process recent events for live dashboards.

A separate batch job can later read the accumulated historical data and generate daily business reports.

The same business data can support both processing styles.

# **16. Important Technologies and Their Roles**

| Technology       | Main role                                       |
| ---------------- | ----------------------------------------------- |
| Hadoop MapReduce | Distributed batch processing                    |
| Apache Spark     | Batch and streaming data processing             |
| Apache Kafka     | Event streaming and storage                     |
| Apache Flink     | Stream processing                               |
| Apache Hive      | SQL-based batch analytics                       |
| Apache Airflow   | Workflow scheduling and orchestration           |
| Databricks       | Unified data engineering and analytics platform |

One important distinction: Spark Structured Streaming and Flink are processing engines, while Kafka is commonly used as an event transport and storage layer.

## **Final Understanding**

CAP Theorem explains the trade-offs distributed databases face when network partitions prevent nodes from communicating. It helps us understand why a system may prioritize strong consistency or availability during a partition.

Batch processing handles accumulated data in groups, making it useful for historical analysis, reporting, and scheduled ETL jobs.

Streaming processing continuously handles incoming events, making it useful for live monitoring, fraud detection, and applications that need fresh results.

Micro-batching, windowing, event time, processing time, and watermarks are additional concepts that explain how modern streaming systems manage continuous data efficiently.