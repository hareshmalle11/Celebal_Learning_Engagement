# **DDL, DML, Constraints and Transactions in SQL**

## **1. Introduction to SQL Commands**

SQL (Structured Query Language) is used to create, manage, retrieve and manipulate data stored in relational databases. SQL commands are classified into different categories based on their purpose.

The major categories are:

1. DDL – Data Definition Language
2. DML – Data Manipulation Language
3. DQL – Data Query Language
4. DCL – Data Control Language
5. TCL – Transaction Control Language

DDL and DML are two important categories used in database management. DDL deals with the structure of database objects, whereas DML deals with the data stored inside those objects.

## **2. Data Definition Language (DDL)**

Data Definition Language (DDL) consists of SQL commands used to define, create and modify the structure of database objects such as tables, schemas and databases.

DDL commands mainly operate on the database structure rather than individual records.

The major DDL commands are:

- CREATE
- ALTER
- DROP
- TRUNCATE
- RENAME

### **2.1 CREATE Command**

The `CREATE` command is used to create new database objects such as databases, tables, views and indexes.

It defines the structure of an object, including its columns, data types and constraints.

**Syntax:**

```
CREATE TABLE table_name (
    column1 datatype,
    column2 datatype,
    column3 datatype
);
```

**Example:**

```
CREATE TABLE employees (
    employee_id INT,
    name VARCHAR(50),
    department VARCHAR(30),
    salary DECIMAL(10,2)
);
```

This statement creates an `employees` table with four columns. Each column has a specified data type that determines the kind of values it can store.

A database can also be created using:

```
CREATE DATABASE company;
```

### **2.2 ALTER Command**

The `ALTER` command is used to modify the structure of an existing database object, particularly a table.

It allows columns and constraints to be added, modified or removed without recreating the entire table.

**A. Adding a column**

```
ALTER TABLE employees
ADD email VARCHAR(100);
```

This adds a new column named `email` to the existing table.

**B. Modifying a column**

```
ALTER TABLE employees
ALTER COLUMN name TYPE VARCHAR(100);
```

This changes the data type or size of the existing column in database systems that support this syntax. The exact syntax differs between database systems.

**C. Dropping a column**

```
ALTER TABLE employees
DROP COLUMN email;
```

This removes the `email` column from the table along with its stored values.

**D. Adding a constraint**

```
ALTER TABLE employees
ADD CONSTRAINT unique_email UNIQUE (email);
```

This adds a unique constraint to the existing `email` column, preventing duplicate non-NULL email values.

### **2.3 DROP Command**

The `DROP` command is used to permanently remove database objects such as tables, databases and views.

**Example:**

```
DROP TABLE employees;
```

This removes the entire `employees` table, including its structure and stored records.

A database can also be removed using:

```
DROP DATABASE company;
```

The `DROP` command should be used carefully because removing an object can result in permanent data loss.

### **2.4 TRUNCATE Command**

The `TRUNCATE` command removes all records from a table while keeping the table structure intact.

**Example:**

```
TRUNCATE TABLE employees;
```

This removes all employee records but retains the table and its columns for future use.

Unlike `DELETE`, `TRUNCATE` does not normally support filtering individual records using a `WHERE` condition. Its transaction and identity-reset behavior varies between database systems.

### **2.5 RENAME Command**

The `RENAME` command is used to change the name of an existing database object.

**Example:**

```
ALTER TABLE employees
RENAME TO staff;
```

This changes the table name from `employees` to `staff` without changing its stored records.

The exact rename syntax depends on the database system.

## **3. Difference Between DELETE, TRUNCATE and DROP**

These three commands are used to remove data or database objects, but their operations are different.

| Feature            | DELETE                              | TRUNCATE                            | DROP                                |
| ------------------ | ----------------------------------- | ----------------------------------- | ----------------------------------- |
| Category           | DML                                 | DDL                                 | DDL                                 |
| Purpose            | Removes selected records.           | Removes all records.                | Removes the entire database object. |
| WHERE condition    | Supported                           | Not supported                       | Not supported                       |
| Table structure    | Retained                            | Retained                            | Removed                             |
| Selective deletion | Yes                                 | No                                  | No                                  |
| Rollback           | Depends on transaction and database | Depends on database and transaction | Depends on database and transaction |

**DELETE example:**

```
DELETE FROM employees
WHERE department = 'HR';
```

Only employees belonging to the HR department are deleted.

**TRUNCATE example:**

```
TRUNCATE TABLE employees;
```

All records are removed, but the table remains.

**DROP example:**

```
DROP TABLE employees;
```

The entire table is removed from the database.

## **4. Data Manipulation Language (DML)**

Data Manipulation Language (DML) consists of SQL commands used to insert, modify and delete records stored in database tables.

Unlike DDL, which deals with the structure of database objects, DML operates on the actual data.

The major DML commands are:

- INSERT
- UPDATE
- DELETE

`SELECT` is commonly taught alongside DML, but it is more precisely classified as DQL (Data Query Language), because its primary purpose is retrieving data.

### **4.1 INSERT Command**

The `INSERT` command is used to add new records into an existing table.

**Syntax:**

```
INSERT INTO table_name (column1, column2, column3)
VALUES (value1, value2, value3);
```

**Example:**

```
INSERT INTO employees
(employee_id, name, department, salary)
VALUES
(101, 'Rahul', 'IT', 45000);
```

This inserts a new employee record into the `employees` table.

Multiple records can also be inserted using a single statement.

```
INSERT INTO employees
(employee_id, name, department, salary)
VALUES
(102, 'Priya', 'HR', 40000),
(103, 'Arjun', 'Finance', 50000);
```

Data can also be inserted into one table using the results of another query through `INSERT INTO ... SELECT`.

### **4.2 UPDATE Command**

The `UPDATE` command is used to modify existing records in a table.

It is generally combined with the `SET` clause to specify the new values and the `WHERE` clause to identify the records that must be modified.

**Example:**

```
UPDATE employees
SET salary = 55000
WHERE employee_id = 101;
```

This updates the salary of the employee whose ID is 101.

Multiple columns can also be updated in the same statement.

```
UPDATE employees
SET department = 'Finance',
    salary = 60000
WHERE employee_id = 102;
```

The `WHERE` clause is important when updating selected records. If it is omitted, all records in the table may be updated.

### **4.3 DELETE Command**

The `DELETE` command is used to remove records from a table.

It can remove selected records using a condition or remove all records when no condition is specified.

**Example:**

```
DELETE FROM employees
WHERE employee_id = 103;
```

This removes the employee record whose ID is 103.

To delete all records:

```
DELETE FROM employees;
```

The table structure remains available after the records are deleted.

## **5. Data Integrity and Constraints**

Constraints are rules applied to table columns to control the type of data that can be stored in a database.

They help maintain data accuracy, consistency and reliability by preventing invalid or duplicate values.

SQL provides several types of constraints.

### **5.1 NOT NULL Constraint**

The `NOT NULL` constraint ensures that a column cannot contain `NULL` values.

It is used when a particular field must always contain a value.

**Example:**

```
CREATE TABLE employees (
    employee_id INT,
    name VARCHAR(50) NOT NULL
);
```

The `name` column must contain a value whenever a record is inserted.

### **5.2 UNIQUE Constraint**

The `UNIQUE` constraint ensures that values in a column or combination of columns are not duplicated.

It is commonly used for email addresses, usernames and other fields that must identify distinct values.

**Example:**

```
CREATE TABLE employees (
    employee_id INT,
    email VARCHAR(100) UNIQUE
);
```

This prevents duplicate non-NULL email values. The treatment of multiple `NULL` values in a unique column depends on the database system.

### **5.3 PRIMARY KEY Constraint**

A `PRIMARY KEY` uniquely identifies every record in a table.

It combines the properties of `UNIQUE` and `NOT NULL`, ensuring that each record has a distinct, non-NULL identifier.

A table can have only one primary key constraint, although that key can consist of multiple columns. Such a key is called a composite primary key.

**Example:**

```
CREATE TABLE employees (
    employee_id INT PRIMARY KEY,
    name VARCHAR(50),
    salary DECIMAL(10,2)
);
```

Here, `employee_id` uniquely identifies each employee.

### **5.4 FOREIGN KEY Constraint**

A `FOREIGN KEY` is used to establish a relationship between two tables.

It ensures that a value in one table corresponds to an existing key value in another referenced table, subject to the configured referential actions.

**Example:**

```
CREATE TABLE departments (
    department_id INT PRIMARY KEY,
    department_name VARCHAR(50)
);

CREATE TABLE employees (
    employee_id INT PRIMARY KEY,
    name VARCHAR(50),
    department_id INT,
    FOREIGN KEY (department_id)
        REFERENCES departments(department_id)
);
```

The `department_id` column in the `employees` table references the `department_id` column in the `departments` table.

This maintains referential integrity by preventing employees from referring to department IDs that do not exist, unless the column value is permitted to be `NULL`.

Foreign keys can also use referential actions such as:

- `ON DELETE CASCADE`: Automatically deletes related child records when the referenced parent record is deleted.
- `ON DELETE SET NULL`: Sets the referencing foreign key values to `NULL` when the referenced record is deleted, provided the column allows it.
- `ON DELETE RESTRICT`: Prevents deletion of a referenced parent record while related child records exist.

### **5.5 CHECK Constraint**

The `CHECK` constraint ensures that values inserted or updated in a column satisfy a specified condition.

It is used to enforce business rules directly at the database level.

**Example:**

```
CREATE TABLE employees (
    employee_id INT PRIMARY KEY,
    name VARCHAR(50),
    salary DECIMAL(10,2)
        CHECK (salary > 0)
);
```

This ensures that the salary must be greater than zero.

### **5.6 DEFAULT Constraint**

The `DEFAULT` constraint specifies a predefined value for a column when an insert operation does not provide a value for that column.

**Example:**

```
CREATE TABLE employees (
    employee_id INT PRIMARY KEY,
    name VARCHAR(50),
    department VARCHAR(30) DEFAULT 'General'
);
```

If a department value is not supplied during insertion, the database assigns `General` as the default value.

### **5.7 Composite Key**

A composite key is a key consisting of two or more columns that together uniquely identify a record.

It is useful when no single column can uniquely identify records.

**Example:**

```
CREATE TABLE student_courses (
    student_id INT,
    course_id INT,
    enrollment_date DATE,
    PRIMARY KEY (student_id, course_id)
);
```

Here, the combination of `student_id` and `course_id` uniquely identifies each student-course relationship. A student can enroll in multiple courses, but the same student-course combination cannot be duplicated.

### **5.8 AUTO INCREMENT / IDENTITY**

Auto-increment or identity functionality automatically generates a new numeric value for a column when a record is inserted.

It is commonly used for primary key columns so that each record receives a unique identifier without requiring the user to provide it manually.

**Example (MySQL):**

```
CREATE TABLE employees (
    employee_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50)
);
```

When a new employee is inserted without specifying `employee_id`, the database generates the value automatically.

Different database systems use different syntax, such as `IDENTITY` in SQL Server and identity columns in PostgreSQL.

## **6. Types of SQL Keys**

Keys are important database elements used to identify records and establish relationships between tables.

| Key           | Description                                                                         |
| ------------- | ----------------------------------------------------------------------------------- |
| Primary Key   | Uniquely identifies each record and cannot contain `NULL`.                          |
| Foreign Key   | Establishes a relationship by referencing a key in another table or the same table. |
| Candidate Key | A minimal set of columns capable of uniquely identifying a record.                  |
| Alternate Key | A candidate key that is not selected as the primary key.                            |
| Composite Key | A key formed using two or more columns.                                             |
| Super Key     | Any set of one or more columns that uniquely identifies a record.                   |

Keys and constraints help maintain entity integrity and referential integrity in relational databases.

## **7. Transactions in SQL**

A transaction is a group of one or more SQL operations treated as a single logical unit of work.

Transactions are used when multiple database operations must be completed together to maintain data consistency.

For example, transferring money between two bank accounts involves two operations:

1. Deducting money from the sender's account.
2. Adding the same amount to the receiver's account.

Both operations must succeed together. If one operation fails, the transaction should be rolled back so that the database does not remain in an incorrect state.

### **7.1 Transaction Control Commands**

SQL provides Transaction Control Language (TCL) commands to manage transactions.

**A. COMMIT**

The `COMMIT` command permanently saves the changes made during the current transaction.

```
COMMIT;
```

After a successful commit, the transaction's changes become permanent according to the database's transaction guarantees.

**B. ROLLBACK**

The `ROLLBACK` command cancels uncommitted changes made during the current transaction.

```
ROLLBACK;
```

It restores the database to the state before the transaction or the relevant savepoint.

**C. SAVEPOINT**

A `SAVEPOINT` creates a temporary point within a transaction to which the transaction can later be rolled back without cancelling all previous operations.

```
SAVEPOINT sp1;
```

To roll back to that savepoint:

```
ROLLBACK TO SAVEPOINT sp1;
```

**D. SET TRANSACTION**

The `SET TRANSACTION` statement is used in supported database systems to configure transaction properties, such as isolation level or access mode.

The exact syntax and available options depend on the database system.

## **8. ACID Properties of Transactions**

ACID represents four important properties that help ensure reliable transaction processing in relational databases.

The four properties are:

1. Atomicity
2. Consistency
3. Isolation
4. Durability

### **8.1 Atomicity**

Atomicity means that a transaction is treated as a single indivisible unit. Either all operations in the transaction are completed successfully, or none of them are applied.

If one operation fails, the transaction is rolled back.

**Example:** During a bank transfer, if money is deducted from one account but the amount cannot be added to the other account, the entire transaction must be rolled back.

### **8.2 Consistency**

Consistency ensures that a transaction moves the database from one valid state to another valid state.

All defined constraints, relationships and database rules must remain satisfied after the transaction completes.

**Example:** If a database requires employee salaries to be greater than zero, a transaction must not leave the database with an employee record having a negative salary.

### **8.3 Isolation**

Isolation ensures that multiple transactions executing at the same time do not interfere with one another in a way that produces incorrect results.

Each transaction should behave as though it is executing independently, according to the selected isolation level.

**Example:** If two users attempt to update the same bank account simultaneously, transaction isolation helps prevent conflicting updates and inconsistent results.

SQL databases provide different isolation levels, including:

- Read Uncommitted
- Read Committed
- Repeatable Read
- Serializable

Higher isolation levels generally provide stronger protection against concurrency problems but may reduce performance or concurrency.

### **8.4 Durability**

Durability ensures that once a transaction is successfully committed, its changes are preserved even if a system failure occurs afterward.

Databases generally achieve durability using mechanisms such as transaction logs and recovery systems.

**Example:** Once a bank transfer is successfully committed, the updated account balances should remain saved even if the database server restarts.

## **9. Example of a Complete SQL Transaction**

The following example demonstrates a bank transfer using transaction commands.

```
BEGIN TRANSACTION;

UPDATE accounts
SET balance = balance - 1000
WHERE account_id = 101;

UPDATE accounts
SET balance = balance + 1000
WHERE account_id = 102;

COMMIT;
```

The transaction deducts 1000 from account 101 and adds 1000 to account 102. If both operations complete successfully, the changes are committed.

If an error occurs before the commit, the transaction can be rolled back:

```
ROLLBACK;
```

In a real banking application, the application must also check that the sender has sufficient funds, that both account IDs exist, and that each update affects the expected number of records before committing. Transaction handling should also account for errors and concurrency.

## **10. Difference Between DDL, DML, DQL, DCL and TCL**

| Category | Full Form                    | Purpose                                   | Common Commands               |
| -------- | ---------------------------- | ----------------------------------------- | ----------------------------- |
| DDL      | Data Definition Language     | Defines and modifies database structures. | CREATE, ALTER, DROP, TRUNCATE |
| DML      | Data Manipulation Language   | Inserts, modifies and deletes records.    | INSERT, UPDATE, DELETE        |
| DQL      | Data Query Language          | Retrieves data from tables.               | SELECT                        |
| DCL      | Data Control Language        | Controls database access and permissions. | GRANT, REVOKE                 |
| TCL      | Transaction Control Language | Manages database transactions.            | COMMIT, ROLLBACK, SAVEPOINT   |

## **11. Important Points**

- DDL commands are used to define and modify database structures.
- DML commands are used to manipulate records stored in tables.
- `CREATE` creates new database objects, while `ALTER` modifies existing objects.
- `DELETE` removes records, `TRUNCATE` removes all records, and `DROP` removes the entire database object.
- Constraints enforce rules and maintain data integrity.
- Primary keys uniquely identify records, while foreign keys establish relationships between tables.
- Transactions group multiple SQL operations into a single logical unit.
- ACID properties ensure reliable and consistent transaction processing.
- `COMMIT` saves transaction changes, while `ROLLBACK` cancels uncommitted changes.

DDL, DML, constraints and transactions form the foundation of relational database management. Together, they provide the ability to create database structures, manipulate stored information, enforce data integrity and perform operations reliably.