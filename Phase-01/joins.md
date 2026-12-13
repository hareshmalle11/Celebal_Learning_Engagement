# **SQL JOINS **

SQL joins are used to combine data from two or more tables based on a related column or a specified condition.

In real-world databases, information is usually stored in multiple tables rather than one large table. Joins help retrieve related information from these tables.

For example:

- Employee details are stored in an `employees` table.
- Department details are stored in a `departments` table.
- Customer information is stored in a `customers` table.
- Orders are stored in an `orders` table.

If you want to display an employee's name along with their department name, you need to join the employee and department tables.

## **1. Sample tables**

We will use these tables throughout the examples so that you can understand exactly how each join works.

**employees**

| employee_id | name  | department_id | manager_id |
| ----------- | ----- | ------------- | ---------- |
| 1           | Asha  | 10            | NULL       |
| 2           | Ravi  | 20            | 1          |
| 3           | Neha  | 10            | 1          |
| 4           | Omar  | 30            | 2          |
| 5           | Isha  | NULL          | 2          |
| 6           | Kiran | 40            | NULL       |

**departments**

| department_id | department_name |
| ------------- | --------------- |
| 10            | IT              |
| 20            | HR              |
| 30            | Sales           |
| 50            | Finance         |

Notice:

- Employee Isha does not belong to any department.
- Department Finance does not have any employee.
- All other department IDs have matching employees.

This sample data will help us understand what happens to matching and non-matching records.

## **2. INNER JOIN**

**What it does:** Returns only the rows that have matching values in both tables based on the join condition.

**When to use:** When you need records that exist in both tables and want to exclude unmatched records.

**Example:** Display employee names along with their department names.

```
SELECT
    e.employee_id,
    e.name,
    d.department_name
FROM employees e
INNER JOIN departments d
    ON e.department_id = d.department_id;
```

**Result:**

| employee_id | name | department_name |
| ----------- | ---- | --------------- |
| 1           | Asha | IT              |
| 2           | Ravi | HR              |
| 3           | Neha | IT              |
| 4           | Omar | Sales           |

Isha is excluded because she has no department. Kiran is excluded because department 40 does not exist in the departments table. Finance is also excluded because it has no matching employee.

**Important points:**

- Only matching records are returned.
- Unmatched rows from both tables are excluded.
- `INNER JOIN` can be written simply as `JOIN`.

```
SELECT e.name, d.department_name
FROM employees e
JOIN departments d
    ON e.department_id = d.department_id;
```

## **3. LEFT JOIN (LEFT OUTER JOIN)**

**What it does:** Returns all records from the left table and matching records from the right table.

If there is no matching record in the right table, its columns contain `NULL`.

**When to use:** When you want to retain every record from your main table, even if related information is missing.

**Example:** Display all employees, including those who do not belong to a department.

```
SELECT
    e.employee_id,
    e.name,
    d.department_name
FROM employees e
LEFT JOIN departments d
    ON e.department_id = d.department_id;
```

**Result:**

| employee_id | name  | department_name |
| ----------- | ----- | --------------- |
| 1           | Asha  | IT              |
| 2           | Ravi  | HR              |
| 3           | Neha  | IT              |
| 4           | Omar  | Sales           |
| 5           | Isha  | NULL            |
| 6           | Kiran | NULL            |

Notice that all six employees are returned.

- Isha has a NULL department because her department ID is NULL.
- Kiran has a NULL department because department 40 has no matching record.

**When is it useful?**

Suppose you are generating an employee report. You want to include every employee, even those whose department information has not been assigned yet.

A LEFT JOIN is suitable because employees are the main records you want to preserve.

## **4. RIGHT JOIN (RIGHT OUTER JOIN)**

**What it does:** Returns all records from the right table and matching records from the left table.

If no matching record exists in the left table, its columns contain `NULL`.

**When to use:** When you want to retain every record from the right-side table, even if no related record exists in the left table.

**Example:** Display all departments, including departments that have no employees.

```
SELECT
    e.name,
    d.department_id,
    d.department_name
FROM employees e
RIGHT JOIN departments d
    ON e.department_id = d.department_id;
```

**Result:**

| name | department_id | department_name |
| ---- | ------------- | --------------- |
| Asha | 10            | IT              |
| Neha | 10            | IT              |
| Ravi | 20            | HR              |
| Omar | 30            | Sales           |
| NULL | 50            | Finance         |

Finance appears even though no employee belongs to it.

**When is it useful?**

When generating a department report, you may want to show every department, including departments with zero employees.

**Important:** RIGHT JOIN can be rewritten as LEFT JOIN by swapping the table order.

```
SELECT
    e.name,
    d.department_id,
    d.department_name
FROM departments d
LEFT JOIN employees e
    ON d.department_id = e.department_id;
```

Both queries produce the same matching and unmatched department records.

## **5. FULL OUTER JOIN (FULL JOIN)**

**What it does:** Returns all matching records and also retains unmatched records from both tables.

If a record has no match on the opposite side, the missing columns are filled with `NULL`.

**When to use:** When you want to compare two tables and identify both matching and non-matching records.

**Example:** Display all employees and all departments, including employees without departments and departments without employees.

```
SELECT
    e.employee_id,
    e.name,
    d.department_id,
    d.department_name
FROM employees e
FULL OUTER JOIN departments d
    ON e.department_id = d.department_id;
```

**Result:**

| employee_id | name  | department_id | department_name |
| ----------- | ----- | ------------- | --------------- |
| 1           | Asha  | 10            | IT              |
| 2           | Ravi  | 20            | HR              |
| 3           | Neha  | 10            | IT              |
| 4           | Omar  | 30            | Sales           |
| 5           | Isha  | NULL          | NULL            |
| 6           | Kiran | NULL          | NULL            |
| NULL        | NULL  | 50            | Finance         |

**When is it useful?**

Imagine you have two customer databases:

- One contains customers registered on your website.
- Another contains customers registered through your mobile application.

You want to compare both databases and identify:

- Customers present in both.
- Customers present only on the website.
- Customers present only on the mobile application.

FULL OUTER JOIN is useful for this type of reconciliation.

**Important:** FULL OUTER JOIN is supported by PostgreSQL and SQL Server, among others. MySQL does not directly support it; it can be emulated using LEFT JOIN, RIGHT JOIN and UNION.

## **6. SELF JOIN**

**What it does:** Joins a table with itself.

Sometimes, related information is stored in the same table. In such cases, you can use a self join to compare or connect different rows of that table.

**When to use:**

- Finding employee-manager relationships.
- Finding employees working under the same manager.
- Finding users referred by other users.
- Comparing records within the same table.

**Example:** Consider the employees table:

| employee_id | name | manager_id |
| ----------- | ---- | ---------- |
| 1           | Asha | NULL       |
| 2           | Ravi | 1          |
| 3           | Neha | 1          |
| 4           | Omar | 2          |
| 5           | Isha | 2          |

Here, `manager_id` refers to another employee's `employee_id`.

We need to display every employee along with their manager's name.

```
SELECT
    e.name AS employee_name,
    m.name AS manager_name
FROM employees e
LEFT JOIN employees m
    ON e.manager_id = m.employee_id;
```

**Result:**

| employee_name | manager_name |
| ------------- | ------------ |
| Asha          | NULL         |
| Ravi          | Asha         |
| Neha          | Asha         |
| Omar          | Ravi         |
| Isha          | Ravi         |

**How does it work?**

- `e` represents the employee's row.
- `m` represents the manager's row.
- Both refer to the same employees table.
- `e.manager_id = m.employee_id` connects an employee to their manager.

We use LEFT JOIN because we also want employees who do not have a manager.

**Another example: Find employees working under the same manager.**

```
SELECT
    e1.name AS employee1,
    e2.name AS employee2,
    e1.manager_id
FROM employees e1
JOIN employees e2
    ON e1.manager_id = e2.manager_id
   AND e1.employee_id < e2.employee_id;
```

The condition `e1.employee_id < e2.employee_id` prevents duplicate pairs and prevents an employee from being matched with themselves.

For example, Ravi and Neha both report to Asha, so they appear as a pair.

## **7. CROSS JOIN**

**What it does:** Returns every possible combination of rows from two tables. It does not require a matching column or join condition.

It is also called a Cartesian product.

**When to use:**

- Generating every possible product-size combination.
- Creating combinations of dates and stores.
- Generating test data.
- Building all possible combinations of categories and options.

**Example:**

`colors`

| color |
| ----- |
| Red   |
| Blue  |
| Green |

`sizes`

| size   |
| ------ |
| Small  |
| Medium |

Query:

```
SELECT
    c.color,
    s.size
FROM colors c
CROSS JOIN sizes s;
```

**Result:**

| color | size   |
| ----- | ------ |
| Red   | Small  |
| Red   | Medium |
| Blue  | Small  |
| Blue  | Medium |
| Green | Small  |
| Green | Medium |

There are 3 colors and 2 sizes, so the result contains:

\\[ 3 \times 2 = 6 \text{ rows} \\]

**Important:** If the first table has 100 rows and the second has 200 rows, CROSS JOIN produces 20,000 combinations.

Be careful with large tables because the result can become extremely large.

## **8. LEFT ANTI JOIN (ANTI JOIN)**

**What it does:** Returns records from the left table that do not have a matching record in the right table.

Unlike a LEFT JOIN, it does not return matched records.

**When to use:**

- Finding customers who have never placed an order.
- Finding products that have never been sold.
- Finding employees who are not assigned to any valid department.
- Identifying records missing from another dataset.

SQL databases commonly implement anti joins using `NOT EXISTS` or `LEFT JOIN ... IS NULL`.

### **Method 1: Using LEFT JOIN and IS NULL**

Consider these tables:

**customers**

| customer_id | customer_name |
| ----------- | ------------- |
| 1           | Asha          |
| 2           | Ravi          |
| 3           | Neha          |
| 4           | Omar          |

**orders**

| order_id | customer_id |
| -------- | ----------- |
| 101      | 1           |
| 102      | 2           |
| 103      | 1           |

We need to find customers who have never placed an order.

```
SELECT
    c.customer_id,
    c.customer_name
FROM customers c
LEFT JOIN orders o
    ON c.customer_id = o.customer_id
WHERE o.order_id IS NULL;
```

**Result:**

| customer_id | customer_name |
| ----------- | ------------- |
| 3           | Neha          |
| 4           | Omar          |

Neha and Omar do not have matching records in the orders table.

**How does it work?**

1. LEFT JOIN retains all customers.
2. Customers with orders receive matching order details.
3. Customers without orders receive NULL in the order columns.
4. `WHERE o.order_id IS NULL` keeps only those unmatched customers.

### **Method 2: Using NOT EXISTS**

This is another common and often clearer way to write an anti join.

```
SELECT
    c.customer_id,
    c.customer_name
FROM customers c
WHERE NOT EXISTS (
    SELECT 1
    FROM orders o
    WHERE o.customer_id = c.customer_id
);
```

**How does it work?**

- `EXISTS` checks whether at least one matching order exists.
- `NOT EXISTS` returns customers for whom no matching order exists.
- `SELECT 1` is used because we only need to check whether a row exists.

### **Method 3: Using NOT IN**

```
SELECT *
FROM customers
WHERE customer_id NOT IN (
    SELECT customer_id
    FROM orders
);
```

This also finds customers without orders, provided the subquery does not return NULL values.

**Important:** `NOT IN` can produce unexpected results if its subquery returns NULL. `NOT EXISTS` is generally safer for this purpose.

## **9. LEFT SEMI JOIN (SEMI JOIN)**

**What it does:** Returns records from the left table only when a matching record exists in the right table.

Unlike INNER JOIN, it does not return columns from the right table and does not multiply left-side rows when multiple matches exist.

**When to use:**

- Finding customers who have placed at least one order.
- Finding products that have been sold.
- Finding employees who belong to an existing department.
- Checking whether a related record exists without retrieving its details.

### **Method 1: Using EXISTS**

```
SELECT
    c.customer_id,
    c.customer_name
FROM customers c
WHERE EXISTS (
    SELECT 1
    FROM orders o
    WHERE o.customer_id = c.customer_id
);
```

**Result:**

| customer_id | customer_name |
| ----------- | ------------- |
| 1           | Asha          |
| 2           | Ravi          |

Asha has two orders, but she appears only once. Ravi has one order.

### **Method 2: Using IN**

```
SELECT *
FROM customers
WHERE customer_id IN (
    SELECT customer_id
    FROM orders
);
```

This also returns customers who have at least one order.

**Important distinction:**

- Semi join: Return records that have a match.
- Anti join: Return records that do not have a match.

In standard SQL, `SEMI JOIN` and `ANTI JOIN` are usually expressed through `EXISTS`, `NOT EXISTS`, or related patterns rather than dedicated JOIN keywords. Some database engines also expose these as logical operations in their execution plans.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://github.com\&sz=32)

GitHub+1



## **10. EQUI JOIN**

**What it does:** Joins two tables using the equality operator (`=`) in the join condition.

It is based on matching equal values in related columns.

**When to use:** When two tables are connected through a common key, such as employee ID, department ID, customer ID, or product ID.

**Example:**

```
SELECT
    e.name,
    d.department_name
FROM employees e
JOIN departments d
    ON e.department_id = d.department_id;
```

Here, the join condition uses `=` to match department IDs.

**Important:** EQUI JOIN is not a separate JOIN keyword. It describes the type of join condition. INNER JOIN, LEFT JOIN and other joins can all use equality conditions.

## **11. NON-EQUI JOIN (THETA JOIN)**

**What it does:** Joins tables using comparison operators other than just equality.

Common operators include:

- `>`
- `<`
- `>=`
- `<=`
- `BETWEEN`
- `<>`

**When to use:**

- Matching employees to salary grades.
- Finding products within price ranges.
- Comparing dates.
- Finding overlapping time periods.

**Example: Employee salary grades**

`employees`

| name | salary |
| ---- | ------ |
| Asha | 30000  |
| Ravi | 55000  |
| Neha | 85000  |

`salary_grades`

| grade | min_salary | max_salary |
| ----- | ---------- | ---------- |
| A     | 20000      | 40000      |
| B     | 40001      | 70000      |
| C     | 70001      | 100000     |

We need to assign a salary grade to each employee.

```
SELECT
    e.name,
    e.salary,
    s.grade
FROM employees e
JOIN salary_grades s
    ON e.salary BETWEEN s.min_salary AND s.max_salary;
```

**Result:**

| name | salary | grade |
| ---- | ------ | ----- |
| Asha | 30000  | A     |
| Ravi | 55000  | B     |
| Neha | 85000  | C     |

Here, we are matching salary ranges instead of matching equal IDs.

## **12. NATURAL JOIN**

**What it does:** Automatically joins two tables using all columns that have the same names in both tables.

You don't explicitly specify the join condition.

**When to use:** Mainly when working with controlled schemas where the common column names and their meanings are guaranteed to be identical.

**Example:**

```
SELECT *
FROM employees
NATURAL JOIN departments;
```

If both tables contain `department_id`, SQL automatically uses it as the join column.

**Why should you be careful?**

Suppose both tables have columns named `department_id` and `city`.

NATURAL JOIN may use both columns as matching conditions, even if you intended to match only department IDs.

This can produce unexpected results when table structures change.

In real projects, explicit `JOIN ... ON` is generally preferable because the relationship is clear.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://www.postgresql.org\&sz=32)

PostgreSQL+1



## **13. LATERAL JOIN**

**What it does:** Allows a subquery in the FROM clause to refer to columns from a table that appears before it.

This is useful when you need to perform a separate calculation or lookup for each row of the outer table.

**When to use:**

- Finding the latest order for each customer.
- Finding the top three products for each category.
- Retrieving the most recent transaction for each account.
- Performing calculations based on each row of another table.

**Example:** Find the latest order for every customer.

```
SELECT
    c.customer_id,
    c.customer_name,
    o.order_id,
    o.order_date
FROM customers c
LEFT JOIN LATERAL (
    SELECT order_id, order_date
    FROM orders o
    WHERE o.customer_id = c.customer_id
    ORDER BY o.order_date DESC
    LIMIT 1
) o ON TRUE;
```

Here:

1. SQL takes a customer from the customers table.
2. The subquery finds that customer's orders.
3. Orders are sorted from newest to oldest.
4. LIMIT 1 selects the latest order.
5. LEFT JOIN preserves customers who have no orders.

**Note:** PostgreSQL supports `LATERAL`. SQL Server has similar functionality through `CROSS APPLY` and `OUTER APPLY`. Syntax varies between databases.

## **14. ON vs USING**

Both are used to specify how two tables should be joined.

### **Using ON**

You explicitly mention the columns from both tables.

```
SELECT e.name, d.department_name
FROM employees e
JOIN departments d
    ON e.department_id = d.department_id;
```

Use `ON` when:

- Column names are different.
- You need multiple conditions.
- You need complex join conditions.
- You want complete control over the matching logic.

### **Using USING**

Used when the matching columns have the same name in both tables.

```
SELECT name, department_name
FROM employees
JOIN departments
USING (department_id);
```

It automatically matches the two `department_id` columns and returns only one copy of the common join column in the result.

**When to use which?**

`ON` is more flexible and commonly used in real-world queries. `USING` is convenient for simple joins with identically named columns.

## **15. Multiple JOINs**

You are not restricted to joining only two tables. You can join several tables in one query.

**Example:**

Suppose you have three tables:

- `employees`
- `departments`
- `locations`

The employees table contains department IDs, and departments contains location IDs.

You want to display employee names, department names, and location names.

```
SELECT
    e.name,
    d.department_name,
    l.location_name
FROM employees e
JOIN departments d
    ON e.department_id = d.department_id
JOIN locations l
    ON d.location_id = l.location_id;
```

**When to use:** When the information you need is distributed across multiple related tables.

You can also mix different join types:

```
SELECT
    e.name,
    d.department_name,
    p.project_name
FROM employees e
LEFT JOIN departments d
    ON e.department_id = d.department_id
INNER JOIN projects p
    ON e.employee_id = p.employee_id;
```

Here, employees are left-joined with departments and inner-joined with projects.

Be careful: the INNER JOIN means employees without matching projects will not appear.

## **16. Important JOIN concepts and mistakes**

These are particularly important when writing real SQL queries because incorrect joins can silently produce incorrect results.

### **A. ON vs WHERE in LEFT JOIN**

This is one of the most common SQL join mistakes.

Suppose you want all employees, but you only want to attach their department information if the department is IT.

**Correct approach:**

```
SELECT e.name, d.department_name
FROM employees e
LEFT JOIN departments d
    ON e.department_id = d.department_id
   AND d.department_name = 'IT';
```

This preserves all employees. Employees outside IT get NULL for the department information.

**Different result:**

```
SELECT e.name, d.department_name
FROM employees e
LEFT JOIN departments d
    ON e.department_id = d.department_id
WHERE d.department_name = 'IT';
```

Here, employees without an IT department match are removed.

The WHERE condition filters after the join, effectively making this behave like an INNER JOIN for this condition.

**Remember:**

- `ON` decides which records match.
- `WHERE` filters the resulting rows.

[image](https://www.google.com/s2/favicons?domain=https://www.postgresql.org\&sz=32)

PostgreSQL+1

### **B. Duplicate rows after JOIN**

Suppose one customer has placed five orders.

When you join customers with orders, that customer appears five times.

```
SELECT
    c.customer_name,
    o.order_id
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id;
```

This is expected because one customer can have multiple orders.

If you only want customer names, use `EXISTS` or `DISTINCT`, depending on your requirement.

```
SELECT DISTINCT c.customer_name
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id;
```

### **C. One-to-many and many-to-many relationships**

**One-to-one:** One record in one table corresponds to one record in another.

Example: one employee and one employee profile.

**One-to-many:** One record in the first table can correspond to multiple records in the second.

Example: one customer can place multiple orders.

**Many-to-many:** Multiple records in one table can relate to multiple records in another.

Example: students can enroll in multiple courses, and each course can have multiple students.

Many-to-many relationships are commonly handled using a junction (bridge) table.

Example:

`students`

| student_id | name |
| ---------- | ---- |
| 1          | Asha |
| 2          | Ravi |

`courses`

| course_id | course_name |
| --------- | ----------- |
| 101       | SQL         |
| 102       | Python      |

`student_courses`

| student_id | course_id |
| ---------- | --------- |
| 1          | 101       |
| 1          | 102       |
| 2          | 101       |

Query:

```
SELECT
    s.name,
    c.course_name
FROM students s
JOIN student_courses sc
    ON s.student_id = sc.student_id
JOIN courses c
    ON sc.course_id = c.course_id;
```

Result:

| name | course_name |
| ---- | ----------- |
| Asha | SQL         |
| Asha | Python      |
| Ravi | SQL         |

### **D. Accidental Cartesian product**

Consider:

```
SELECT *
FROM employees, departments;
```

Without a matching condition, this produces every possible combination of employees and departments.

If there are 100 employees and 10 departments, the result contains 1,000 rows.

This is effectively a CROSS JOIN.

Always check your join conditions when you see unexpectedly large result sets.

### **E. Joining tables with NULL values**

Normally, this condition:

```
ON a.department_id = b.department_id
```

does not match NULL with NULL.

SQL treats comparisons involving NULL as unknown, not true.

If NULL values should match each other, use database-specific null-safe comparison syntax or an explicit condition.

For example, in PostgreSQL:

```
ON a.department_id IS NOT DISTINCT FROM b.department_id
```

## **17. JOIN comparison – quick reference**

| JOIN type       | What it returns                          | When to use                       |
| --------------- | ---------------------------------------- | --------------------------------- |
| INNER JOIN      | Matching records only                    | Retrieve related records          |
| LEFT JOIN       | All left + matching right                | Preserve all left records         |
| RIGHT JOIN      | All right + matching left                | Preserve all right records        |
| FULL OUTER JOIN | All records from both sides              | Compare or reconcile datasets     |
| SELF JOIN       | A table joined with itself               | Employee-manager relationships    |
| CROSS JOIN      | Every possible combination               | Generate combinations             |
| LEFT SEMI JOIN  | Left records having a match              | Find customers who ordered        |
| LEFT ANTI JOIN  | Left records without a match             | Find customers who never ordered  |
| EQUI JOIN       | Join using equality                      | Match IDs or keys                 |
| NON-EQUI JOIN   | Join using ranges or comparisons         | Salary grades, date ranges        |
| NATURAL JOIN    | Automatically matches same-named columns | Controlled schemas                |
| LATERAL JOIN    | Subquery depending on preceding rows     | Latest or top-N records per group |

## **18. How to choose the correct JOIN**

Think about what you want to retain before writing the query.

| Requirement                               | Use                              |
| ----------------------------------------- | -------------------------------- |
| Only records matching in both tables      | INNER JOIN                       |
| Every employee, even without a department | LEFT JOIN                        |
| Every department, even without employees  | RIGHT JOIN or reversed LEFT JOIN |
| Every record from both tables             | FULL OUTER JOIN                  |
| Employee and manager names from one table | SELF JOIN                        |
| Every possible combination                | CROSS JOIN                       |
| Customers who have placed orders          | SEMI JOIN / EXISTS               |
| Customers who have never placed orders    | ANTI JOIN / NOT EXISTS           |
| Salary matched to a salary range          | NON-EQUI JOIN                    |
| Latest order for every customer           | LATERAL JOIN                     |

