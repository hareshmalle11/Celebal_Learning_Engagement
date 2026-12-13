# **Data Modeling Basics – Normalization, Star vs Snowflake Schema, Fact vs Dimension Tables**

Data modeling is the process of organizing data into tables and defining relationships between them so that data can be stored, managed, and retrieved efficiently.

In Enterprise Data Warehousing (EDW), data modeling is important because organizations collect data from multiple sources and need to organize it for reporting, analysis, and business decision-making.

For example, an e-commerce company collects different types of information:

- Customer details
- Product details
- Order information
- Payment information
- Sales transactions

Instead of storing everything randomly, data modeling defines how this information should be structured and how different pieces of information are connected.

There are three important concepts to understand:

1. Normalization (1NF–3NF)
2. Fact Tables vs Dimension Tables
3. Star Schema vs Snowflake Schema

## **1. Normalization (1NF–3NF)**

**Normalization is the process of organizing data into multiple related tables to reduce unnecessary duplication and maintain data consistency.**

Consider an employee table:

| Employee ID | Employee Name | Department ID | Department Name |
| ----------- | ------------- | ------------- | --------------- |
| E101        | Rahul         | D01           | IT              |
| E102        | Priya         | D02           | HR              |
| E103        | Kiran         | D01           | IT              |

Here, the department name IT is repeated for multiple employees.

If the department name changes, we need to update multiple records. If we miss one record, inconsistent information can exist in the database.

Normalization helps solve such problems by separating related information into different tables.

Before understanding the normal forms, we should understand three problems caused by poor database design:

- **Insertion Anomaly:** Difficulty inserting information without inserting unrelated information. For example, adding a new department when no employee has joined it yet.
- **Update Anomaly:** The same information must be updated in multiple records. For example, changing the IT department name in every employee record.
- **Deletion Anomaly:** Deleting one record accidentally removes other important information. For example, deleting the only employee in a department might also remove the department information.

Normalization is used to prevent these problems.

### **1.1 First Normal Form (1NF)**

A table is in First Normal Form (1NF) when:

- Every cell contains only one atomic value.
- There are no multiple values stored in a single cell.
- There are no repeating groups of columns.
- Each record can be uniquely identified.

The most important concept here is **Atomicity**, which means each cell should contain one individual value.

**Example – Before 1NF**

| Student ID | Student Name | Subjects          |
| ---------- | ------------ | ----------------- |
| S101       | Rahul        | Python, SQL, Java |
| S102       | Priya        | Python, Java      |

Here, the Subjects column contains multiple values in a single cell.

This creates difficulties when searching for a particular subject or counting how many students enrolled in it.

**After 1NF**

| Student ID | Student Name | Subject |
| ---------- | ------------ | ------- |
| S101       | Rahul        | Python  |
| S101       | Rahul        | SQL     |
| S101       | Rahul        | Java    |
| S102       | Priya        | Python  |
| S102       | Priya        | Java    |

Now every cell contains one individual value, and each student-subject combination is represented separately.

**Remember:** 1NF = One value per cell.

### **1.2 Second Normal Form (2NF)**

A table is in Second Normal Form (2NF) when:

1. It is already in 1NF.
2. Every non-key attribute depends on the entire candidate key, not just a part of a composite key.

To understand this, we need to know two concepts.

**Composite Key:** A key formed using two or more columns to uniquely identify a record.

For example, consider a student enrollment table.

| Student ID | Course ID | Student Name | Course Name | Marks |
| ---------- | --------- | ------------ | ----------- | ----- |
| S101       | C01       | Rahul        | Python      | 85    |
| S101       | C02       | Rahul        | SQL         | 90    |
| S102       | C01       | Priya        | Python      | 88    |

Here, Student ID alone cannot identify a record because one student can enroll in multiple courses.

Similarly, Course ID alone cannot identify a record because multiple students can enroll in the same course.

Therefore, the combination of Student ID and Course ID forms the composite key.

**Partial Dependency:** When a non-key attribute depends on only a part of a composite key instead of the entire key, it is called partial dependency.

In the above table:

- Student Name depends only on Student ID.
- Course Name depends only on Course ID.
- Marks depends on both Student ID and Course ID.

This creates partial dependency and violates 2NF.

**After 2NF**, we separate the information into three tables.

Students:

| Student ID | Student Name |
| ---------- | ------------ |
| S101       | Rahul        |
| S102       | Priya        |

Courses:

| Course ID | Course Name |
| --------- | ----------- |
| C01       | Python      |
| C02       | SQL         |

Enrollments:

| Student ID | Course ID | Marks |
| ---------- | --------- | ----- |
| S101       | C01       | 85    |
| S101       | C02       | 90    |
| S102       | C01       | 88    |

Now student information is stored separately, course information is stored separately, and enrollment details are maintained in another table.

The Enrollment table uses Student ID and Course ID together to identify each record.

**Remember:** 2NF = Remove partial dependency.

### **1.3 Third Normal Form (3NF)**

A table is in Third Normal Form (3NF) when:

1. It is already in 2NF.
2. Non-key attributes do not have transitive dependencies on the candidate keys.

**Transitive Dependency:** When a non-key attribute depends on another non-key attribute instead of directly depending on the key.

Consider this employee table:

| Employee ID | Employee Name | Department ID | Department Name |
| ----------- | ------------- | ------------- | --------------- |
| E101        | Rahul         | D01           | IT              |
| E102        | Priya         | D02           | HR              |
| E103        | Kiran         | D01           | IT              |

Here:

- Employee ID determines Department ID.
- Department ID determines Department Name.

The relationship is:

\\[ Employee\ ID \rightarrow Department\ ID \\]

\\[ Department\ ID \rightarrow Department\ Name \\]

Department Name depends on Department ID, which is another non-key attribute.

This is a transitive dependency.

**After 3NF**, we separate the tables.

Employees:

| Employee ID | Employee Name | Department ID |
| ----------- | ------------- | ------------- |
| E101        | Rahul         | D01           |
| E102        | Priya         | D02           |
| E103        | Kiran         | D01           |

Departments:

| Department ID | Department Name |
| ------------- | --------------- |
| D01           | IT              |
| D02           | HR              |

Now department details are stored only once, and Employee records reference the department through Department ID.

**Remember:** 3NF = Remove transitive dependencies of non-key attributes.

### **Summary of Normalization**

| Normal Form | Main Concept                 |
| ----------- | ---------------------------- |
| 1NF         | One atomic value per cell    |
| 2NF         | Remove partial dependency    |
| 3NF         | Remove transitive dependency |

Normalization is commonly used in OLTP systems because these systems frequently perform insertions, updates, and deletions. Maintaining consistent and non-redundant data is important for their operation.

## **2. Fact Tables vs Dimension Tables**

In data warehousing, we commonly use a technique called **Dimensional Modeling**.

Dimensional modeling organizes data into two major types of tables:

1. Fact Tables
2. Dimension Tables

Consider an e-commerce company that wants to analyze its sales.

The business wants to answer questions such as:

- How much revenue was generated?
- Which product generated the highest revenue?
- Which customer purchased a particular product?
- On which date did the purchase happen?
- Which location generated the most sales?

To answer these questions, we need measurable information and descriptive information.

The measurable information is stored in fact tables, while descriptive information is stored in dimension tables.

### **2.1 Fact Table**

A fact table stores measurable business events or transactions.

It generally contains:

- Foreign keys connecting to dimension tables.
- Numerical measurements called facts.
- Sometimes transaction identifiers and other event-related details.

Consider an online shopping company.

Whenever a customer purchases a product, the company records the product, customer, date, quantity, and sales amount.

These transaction details can be stored in a Fact Sales table.

**Example: Fact Sales**

| Date Key | Product Key | Customer Key | Quantity | Sales Amount |
| -------- | ----------- | ------------ | -------- | ------------ |
| 101      | P01         | C01          | 2        | 50000        |
| 102      | P02         | C02          | 1        | 20000        |
| 103      | P03         | C01          | 3        | 3000         |

Here:

- Date Key identifies when the transaction happened.
- Product Key identifies which product was purchased.
- Customer Key identifies who purchased the product.
- Quantity represents the number of products sold.
- Sales Amount represents the revenue generated.

The first three columns are foreign keys referencing dimension tables.

Quantity and Sales Amount are called **Measures** because they are numerical values used for business analysis.

For example, the company can calculate total revenue:

\\[ Total\ Revenue = \sum Sales\ Amount \\]

It can also calculate total products sold:

\\[ Total\ Quantity = \sum Quantity \\]

### **Types of Measures**

Measures are generally classified into three categories.

**1. Additive Measures**

These can be added across all relevant dimensions.

Example: Sales Amount and Quantity.

If sales are 10,000 on Monday and 20,000 on Tuesday, total sales are 30,000.

**2. Semi-Additive Measures**

These can be added across some dimensions but not all dimensions.

Example: Bank Account Balance.

You can add the balances of different accounts on the same date, but adding the daily balances of one account across multiple dates does not give its actual balance.

**3. Non-Additive Measures**

These cannot be meaningfully added.

Example: Percentages, ratios, and profit margins.

If one product has a 20% profit margin and another has a 40% profit margin, adding them does not give the overall profit margin. It must be calculated using total profit and total revenue.

### **2.2 Grain of a Fact Table**

Another important concept in fact tables is **Grain**.

Grain defines exactly what one row in a fact table represents.

For example, consider two possible designs.

**One row per order:**

| Order ID | Customer | Total Amount |
| -------- | -------- | ------------ |
| O101     | Rahul    | 51000        |
| O102     | Priya    | 20000        |

Here, each row represents one complete order.

**One row per order item:**

| Order ID | Product | Quantity | Amount |
| -------- | ------- | -------- | ------ |
| O101     | Laptop  | 1        | 50000  |
| O101     | Mouse   | 1        | 1000   |
| O102     | Mobile  | 1        | 20000  |

Here, each row represents one product within an order.

Both designs are valid, but their grains are different.

The second design provides more detailed product-level information.

Grain must be defined before designing a fact table because it determines the level of detail available for analysis.

### **2.3 Dimension Table**

A dimension table stores descriptive information that provides context to the measurements in a fact table.

A fact table tells us what happened and how much. Dimension tables help us understand who, what, when, where, and how.

For example, the Fact Sales table contains Product Key, but it does not contain complete product information.

We use a Product Dimension to obtain that information.

**Dim Product**

| Product Key | Product Name | Category    | Brand    |
| ----------- | ------------ | ----------- | -------- |
| P01         | Laptop       | Electronics | Dell     |
| P02         | Mobile       | Electronics | Samsung  |
| P03         | Mouse        | Accessories | Logitech |

Similarly, we can create:

**Dim Customer**

| Customer Key | Customer Name | Gender | City      |
| ------------ | ------------- | ------ | --------- |
| C01          | Rahul         | Male   | Hyderabad |
| C02          | Priya         | Female | Chennai   |

**Dim Date**

| Date Key | Full Date  | Month    | Quarter | Year |
| -------- | ---------- | -------- | ------- | ---- |
| 101      | 2026-12-01 | December | Q4      | 2026 |
| 102      | 2026-12-02 | December | Q4      | 2026 |

**Dim Location**

| Location Key | City      | State      | Country |
| ------------ | --------- | ---------- | ------- |
| L01          | Hyderabad | Telangana  | India   |
| L02          | Chennai   | Tamil Nadu | India   |

These dimension tables provide descriptive information for the records stored in the Fact Sales table.

### **Surrogate Key in Dimension Tables**

A surrogate key is an artificially generated unique identifier used to identify a record in a data warehouse.

For example:

| Product Key | Product ID | Product Name |
| ----------- | ---------- | ------------ |
| 1           | PR01       | Laptop       |
| 2           | PR02       | Mobile       |
| 3           | PR03       | Mouse        |

Here:

- Product ID is the original business identifier.
- Product Key is the surrogate key generated for the warehouse.

Surrogate keys are useful when data comes from multiple source systems that may have overlapping IDs.

They are also important when tracking historical changes in dimension records, such as a customer changing their city.

### **2.4 Fact Table vs Dimension Table**

| Feature  | Fact Table                              | Dimension Table                 |
| -------- | --------------------------------------- | ------------------------------- |
| Purpose  | Stores business events and measurements | Stores descriptive information  |
| Data     | Numerical measures and foreign keys     | Descriptive attributes          |
| Size     | Usually very large                      | Usually comparatively smaller   |
| Keys     | Contains foreign keys                   | Contains primary/surrogate keys |
| Examples | Sales, Quantity, Profit                 | Customer, Product, Date         |

**Easy way to remember:**

- Fact = What happened and how much?
- Dimension = Who, What, When, Where?

For example, to find the total sales generated by Dell laptops in Hyderabad during December 2026:

- Fact Sales provides the sales amount.
- Product Dimension identifies Dell laptops.
- Location Dimension identifies Hyderabad.
- Date Dimension identifies December 2026.

The fact and dimension tables work together to answer the business question.

## **3. Star Schema vs Snowflake Schema**

Star Schema and Snowflake Schema are two dimensional modeling approaches used in data warehouses.

Both use fact tables and dimension tables, but they organize dimension information differently.

### **3.1 Star Schema**

A Star Schema is a data warehouse design in which a central fact table connects directly to multiple dimension tables.

It is called a Star Schema because its structure resembles a star, with the fact table at the center and dimension tables surrounding it.

For example, an e-commerce sales warehouse might contain:

- Fact Sales
- Dim Customer
- Dim Product
- Dim Date
- Dim Location

Every dimension connects directly to Fact Sales through its corresponding key.

In a Star Schema, dimension tables are generally **denormalized**. This means related descriptive information is stored together in one table, even if some values are repeated.

For example:

**Dim Product**

| Product Key | Product Name | Category    | Category Description |
| ----------- | ------------ | ----------- | -------------------- |
| P01         | Laptop       | Electronics | Electronic Devices   |
| P02         | Mobile       | Electronics | Electronic Devices   |
| P03         | Mouse        | Accessories | Computer Accessories |

Notice that the category description is repeated for products belonging to the same category.

This repetition is accepted because it makes analytical queries simpler.

**Advantages of Star Schema:**

- Simple structure that is easy to understand.
- Fewer joins are required to retrieve information.
- Easier to write analytical SQL queries.
- Suitable for reporting and business intelligence.
- Generally provides efficient analytical query performance.

**Disadvantages:**

- Some descriptive information is repeated.
- Dimension tables may contain more redundant data.
- Changes to descriptive information need proper maintenance.

### **3.2 Snowflake Schema**

A Snowflake Schema is similar to a Star Schema, but its dimension tables are further divided into smaller related tables.

In simple terms, it applies normalization to dimension tables to reduce repeated descriptive information.

Consider the same Product Dimension.

In a Star Schema, product and category details are stored together.

In a Snowflake Schema, category information is separated.

**Dim Product**

| Product Key | Product Name | Category Key |
| ----------- | ------------ | ------------ |
| P01         | Laptop       | CAT01        |
| P02         | Mobile       | CAT01        |
| P03         | Mouse        | CAT02        |

**Dim Category**

| Category Key | Category Name | Description          |
| ------------ | ------------- | -------------------- |
| CAT01        | Electronics   | Electronic Devices   |
| CAT02        | Accessories   | Computer Accessories |

Now the Product table connects to the Category table using Category Key.

Instead of repeating category descriptions for every product, the information is stored in one place.

The same concept can be applied to geographical hierarchies.

For example:

- City
- State
- Country

These can be maintained in separate related tables rather than storing every level of geographical information in one dimension table.

**Advantages of Snowflake Schema:**

- Reduces repeated descriptive information.
- Provides better organization for complex hierarchies.
- Makes centralized maintenance of dimension attributes easier.
- Can reduce dimension storage requirements.

**Disadvantages:**

- More joins are required.
- SQL queries become more complex.
- The structure can be harder for business users to understand.
- Additional joins may affect query performance.

### **3.3 Star Schema vs Snowflake Schema**

| Feature          | Star Schema                        | Snowflake Schema   |
| ---------------- | ---------------------------------- | ------------------ |
| Structure        | Simple                             | More complex       |
| Dimension tables | Generally denormalized             | Further normalized |
| Data duplication | More                               | Less               |
| Number of tables | Fewer                              | More               |
| Joins            | Fewer                              | More               |
| Query complexity | Lower                              | Higher             |
| Maintenance      | Simpler for straightforward models | More involved      |

The choice depends on the business requirements, analytical workload, data structure, and database platform.

Star Schema is commonly preferred when simple analytical access and fewer joins are important. Snowflake Schema can be useful when dimensions have complex hierarchies or when separating descriptive information provides maintenance benefits.

## **4. How These Concepts Fit into EDW**

Now let's connect all three concepts in a real data engineering environment.

Consider an e-commerce company that collects customer, product, order, and payment information through its applications.

**Step 1: Operational Database**

The company initially stores its daily transaction data in operational databases.

These databases commonly use normalization (1NF, 2NF, and 3NF) to reduce duplication and maintain consistency.

For example:

- Customer table
- Product table
- Orders table
- Payments table

**Step 2: ETL/ELT Process**

When the organization wants to analyze its historical data, it extracts data from different operational systems.

The data is cleaned, transformed, integrated, and loaded into the Enterprise Data Warehouse.

**Step 3: Data Warehouse Modeling**

Inside the warehouse, dimensional modeling can organize data into:

- Fact tables containing business measurements.
- Dimension tables containing descriptive information.

These tables can be arranged using Star Schema or Snowflake Schema.

**Step 4: Analytics and Reporting**

Business analysts can use the warehouse to calculate revenue, identify sales trends, compare regions, and understand customer purchasing behavior.

The overall flow looks like this:

**EDW Data Modeling Flow**

**OLTP Database**

Normalized tables (1NF, 2NF, 3NF)

Customers · Products · Orders · Payments

ETL / ELT – Extract, Transform, Load

**Enterprise Data Warehouse**

Dimensional Modeling

Fact Sales · Dim Product · Dim Customer · Dim Date

Star Schema / Snowflake Schema

**Analytics and Reporting**

Revenue · Sales Trends · Customer Analysis

The key distinction is that normalization and dimensional modeling solve different problems.

- Normalization focuses on reducing redundancy and maintaining consistency in relational databases.
- Dimensional modeling focuses on organizing business data for analytical queries.
- Fact tables store measurable business events.
- Dimension tables provide descriptive context.
- Star Schema keeps dimensions directly connected to the fact table.
- Snowflake Schema further normalizes dimension tables into related structures.

