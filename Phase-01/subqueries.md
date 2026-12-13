# **Subqueries and CTEs in SQL**

## **1. Introduction to Subqueries**

A subquery is an SQL query written inside another SQL query. It is also known as an **inner query**, while the query containing it is called the **outer query** or **main query**.

Subqueries are used when a query requires the result of another query to retrieve, filter, compare, insert, update, or delete data. They help solve complex database operations by dividing them into smaller queries.

A subquery is generally enclosed within parentheses.

**Example:**

```
SELECT *
FROM employees
WHERE salary > (
    SELECT AVG(salary)
    FROM employees
);
```

The inner query calculates the average salary of all employees. The outer query uses that result to retrieve employees whose salaries are greater than the calculated average.

In a non-correlated subquery, the inner query can execute independently of the outer query. Its result is then used by the main query.

## **2. Types of Subqueries**

SQL subqueries are commonly classified into three main types:

1. Scalar Subquery
2. Multiple-Row Subquery
3. Correlated Subquery

### **2.1 Scalar Subquery**

A scalar subquery is a subquery that returns exactly one row and one column. Its result is a single value that can be used in comparison operations or as part of another SQL expression.

Scalar subqueries are commonly used with comparison operators such as `=`, `>`, `<`, `>=` and `<=`.

**Example:**

```
SELECT name, salary
FROM employees
WHERE salary > (
    SELECT AVG(salary)
    FROM employees
);
```

The inner query returns a single average salary value. The outer query compares each employee's salary with that value and retrieves employees earning more than the average.

A scalar subquery can also be used in the `SELECT`, `WHERE` and `FROM` clauses. When used as a scalar expression, it must return only one row and one column. Returning multiple rows or columns in this context causes an error.

### **2.2 Multiple-Row Subquery**

A multiple-row subquery returns more than one row. It is useful when the result of the inner query contains multiple values that must be compared with values in the outer query.

Multiple-row subqueries can be divided into two categories.

**A. Single-column, multiple-row subquery**

This type returns multiple rows but only one column. The returned values are commonly compared using operators such as `IN` and `NOT IN`.

**Example:**

```
SELECT *
FROM departments
WHERE department_name NOT IN (
    SELECT DISTINCT department_name
    FROM employees
);
```

The inner query retrieves the department names that have employees. The outer query retrieves departments whose names are not present in that result. This identifies departments that currently have no employees.

**B. Multiple-column, multiple-row subquery**

This type returns multiple rows and multiple columns. The outer query must compare corresponding columns with the values returned by the inner query.

**Example:**

```
SELECT *
FROM employees
WHERE (department_name, salary) IN (
    SELECT department_name, MAX(salary)
    FROM employees
    GROUP BY department_name
);
```

The inner query finds the highest salary in each department. The outer query compares both the department name and salary to identify employees who earn the highest salary in their respective departments.

This type of comparison is known as a row-value comparison. Its exact syntax and support can vary between database systems.

### **2.3 Correlated Subquery**

A correlated subquery is a subquery that depends on values from the outer query. Unlike a normal subquery, it cannot be executed independently because it refers to one or more columns from the outer query.

Conceptually, the inner query is evaluated for each candidate row processed by the outer query. The result of the inner query is used to determine whether the current outer row satisfies the required condition.

**Example:**

```
SELECT e.name, e.salary, e.department_name
FROM employees e
WHERE e.salary > (
    SELECT AVG(e2.salary)
    FROM employees e2
    WHERE e2.department_name = e.department_name
);
```

The inner query calculates the average salary for the department of the current employee. The outer query compares the employee's salary with that department's average salary.

As a result, the query retrieves employees earning more than the average salary in their own departments.

Correlated subqueries are particularly useful for comparing individual records with related records in another query. They are also commonly used with `EXISTS` and `NOT EXISTS`.

**Difference between normal and correlated subqueries:**

| Normal Subquery                                      | Correlated Subquery                                              |
| ---------------------------------------------------- | ---------------------------------------------------------------- |
| Executes independently of the outer query.           | Depends on values from the outer query.                          |
| Does not require columns from the outer query.       | Refers to columns from the outer query.                          |
| Its result can be reused by the outer query.         | Conceptually evaluated for each candidate outer row.             |
| Often used for overall averages and lists of values. | Often used for department-wise comparisons and existence checks. |

Correlated subqueries can involve additional processing, particularly when the outer query handles a large number of records. However, database optimizers may transform them into more efficient execution plans.

## **3. Operators Used with Subqueries**

Different SQL operators are used depending on the type of result returned by a subquery.

### **3.1 IN Operator**

The `IN` operator checks whether a value matches any value returned by the subquery.

**Example:**

```
SELECT *
FROM employees
WHERE department_name IN (
    SELECT department_name
    FROM departments
    WHERE location = 'Hyderabad'
);
```

The inner query retrieves department names located in Hyderabad. The outer query returns employees belonging to those departments.

### **3.2 NOT IN Operator**

The `NOT IN` operator retrieves records whose values do not match any value returned by the subquery.

It is useful for identifying records that are not present in another set of results.

One important consideration is `NULL`. If the subquery returns a `NULL` value, `NOT IN` may produce unexpected results because SQL uses three-valued logic for comparisons involving `NULL`. Therefore, it is important to ensure that the subquery does not return unwanted `NULL` values.

### **3.3 EXISTS Operator**

The `EXISTS` operator checks whether a subquery returns at least one row. It returns true when matching records exist and false when no records are found.

It is commonly used with correlated subqueries to check whether related records exist in another table.

**Example:**

```
SELECT *
FROM departments d
WHERE EXISTS (
    SELECT 1
    FROM employees e
    WHERE e.department_name = d.department_name
);
```

This query retrieves departments that have at least one employee.

The value selected inside the `EXISTS` subquery is not important. The operator checks only whether the subquery returns a row.

### **3.4 NOT EXISTS Operator**

The `NOT EXISTS` operator checks whether a subquery returns no rows. It is commonly used to identify records that do not have matching records in another table.

**Example:**

```
SELECT *
FROM departments d
WHERE NOT EXISTS (
    SELECT 1
    FROM employees e
    WHERE e.department_name = d.department_name
);
```

This query retrieves departments that do not have any employees.

`NOT EXISTS` is often preferred for existence checks when the related column may contain `NULL` values, because it avoids the particular `NULL` problem associated with `NOT IN`.

## **4. Nested Subqueries**

A nested subquery is a query that contains another subquery inside it. In other words, a subquery can itself contain another subquery, creating multiple levels of nested queries.

Nested subqueries are useful when a problem requires several intermediate calculations before producing the final result.

**Example:**

```
SELECT *
FROM (
    SELECT store_name, SUM(price) AS total_sales
    FROM sales
    GROUP BY store_name
) AS store_sales
WHERE total_sales > (
    SELECT AVG(total_sales)
    FROM (
        SELECT SUM(price) AS total_sales
        FROM sales
        GROUP BY store_name
    ) AS average_sales
);
```

The inner calculation first determines the total sales for each store. Another subquery calculates the average of those store-wise totals. Finally, the outer query retrieves stores whose total sales are greater than the average.

Nested subqueries allow complex operations to be divided into smaller logical steps. However, excessive nesting can make queries difficult to read and maintain.

## **5. Common Clauses Where Subqueries Are Used**

Subqueries can be placed in different parts of an SQL statement depending on the requirement.

### **5.1 Subquery in the WHERE Clause**

A subquery in the `WHERE` clause is used to filter records based on the result of another query.

**Example:**

```
SELECT *
FROM employees
WHERE salary > (
    SELECT AVG(salary)
    FROM employees
);
```

It retrieves employees whose salaries are greater than the overall average salary.

### **5.2 Subquery in the FROM Clause**

A subquery in the `FROM` clause is treated as a temporary result table, also known as a **derived table**. It must generally be given an alias so that the outer query can refer to it.

**Example:**

```
SELECT store_name, total_sales
FROM (
    SELECT store_name, SUM(price) AS total_sales
    FROM sales
    GROUP BY store_name
) AS store_data;
```

The inner query calculates the total sales for each store. The outer query retrieves the calculated results from the derived table.

This approach is useful when an intermediate result needs to be treated like a table for further operations.

### **5.3 Subquery in the SELECT Clause**

A subquery can be included in the `SELECT` clause to calculate an additional value for the result.

When used as a scalar expression, it must return exactly one value.

**Example:**

```
SELECT
    name,
    salary,
    (SELECT AVG(salary) FROM employees) AS average_salary
FROM employees;
```

This query displays each employee's name and salary along with the average salary of all employees.

A scalar subquery in the `SELECT` clause can be useful for displaying calculated information. However, when the same result can be obtained through a join or another approach, that alternative may be clearer or more efficient.

### **5.4 Subquery in the HAVING Clause**

A subquery in the `HAVING` clause is used to filter grouped results based on a value returned by another query.

It is especially useful when aggregate values such as `SUM()`, `AVG()` or `COUNT()` must be compared with another calculated result.

**Example:**

```
SELECT store_name, SUM(quantity) AS total_quantity
FROM sales
GROUP BY store_name
HAVING SUM(quantity) > (
    SELECT AVG(quantity)
    FROM sales
);
```

The outer query calculates the total quantity sold by each store. The subquery calculates the average quantity from the sales records. The `HAVING` clause filters the grouped results based on the comparison.

## **6. Common Table Expressions (CTEs)**

A Common Table Expression (CTE) is a named temporary result set defined using the `WITH` clause. It allows a complex query to be divided into smaller, more readable sections.

A CTE exists only for the duration of the SQL statement in which it is defined. It is not a permanently stored database table.

**Syntax:**

```
WITH cte_name AS (
    SELECT column1, column2
    FROM table_name
    WHERE condition
)
SELECT *
FROM cte_name;
```

**Example:**

```
WITH department_average AS (
    SELECT department_name, AVG(salary) AS avg_salary
    FROM employees
    GROUP BY department_name
)
SELECT e.name, e.salary, d.avg_salary
FROM employees e
JOIN department_average d
    ON e.department_name = d.department_name
WHERE e.salary > d.avg_salary;
```

The CTE calculates the average salary for each department and gives the result the name `department_average`. The main query uses this result to retrieve employees earning more than their department's average salary.

### **Advantages of CTEs**

- Improve query readability and organization.
- Reduce repetition when the same intermediate result is required multiple times.
- Make complex SQL statements easier to understand and maintain.
- Allow multiple CTEs to be defined and used within a single query.
- Support recursive operations in databases that provide recursive CTE functionality.

### **6.1 Multiple CTEs**

Multiple CTEs can be defined within the same `WITH` clause. One CTE can also use the result of a previously defined CTE.

**Example:**

```
WITH department_average AS (
    SELECT department_name, AVG(salary) AS avg_salary
    FROM employees
    GROUP BY department_name
),
above_average AS (
    SELECT e.name, e.salary, e.department_name
    FROM employees e
    JOIN department_average d
        ON e.department_name = d.department_name
    WHERE e.salary > d.avg_salary
)
SELECT *
FROM above_average;
```

The first CTE calculates department-wise average salaries. The second CTE identifies employees earning above those averages. The final query retrieves the result from the second CTE.

### **6.2 Recursive CTE**

A recursive CTE is a special type of CTE that refers to its own result. It is used when data has a hierarchical or repetitive relationship.

A recursive CTE generally consists of three important parts:

- **Anchor query:** Defines the initial result or starting records.
- **Recursive query:** Uses the previous result to generate additional records.
- **Termination condition:** Controls when the recursion should stop.

**Example:**

```
WITH RECURSIVE numbers(n) AS (
    SELECT 1

    UNION ALL

    SELECT n + 1
    FROM numbers
    WHERE n < 5
)
SELECT *
FROM numbers;
```

The anchor query starts with the value 1. The recursive part repeatedly adds 1 until the condition is no longer satisfied. The final result contains numbers from 1 to 5.

Recursive CTEs are commonly used for employee-manager hierarchies, organizational structures, category trees and hierarchical data. Proper termination conditions are important to prevent infinite recursion.

## **7. Subqueries in INSERT Statements**

Subqueries can be used with the `INSERT` statement to insert data into a table based on records retrieved from existing tables.

This is useful when data must be transferred from one table to another without manually specifying every value.

**Example:**

```
INSERT INTO employee_history (
    employee_id,
    name,
    department_name,
    salary
)
SELECT e.employee_id, e.name, e.department_name, e.salary
FROM employees e
WHERE NOT EXISTS (
    SELECT 1
    FROM employee_history h
    WHERE h.employee_id = e.employee_id
);
```

The query retrieves employee details from the existing `employees` table and inserts them into the `employee_history` table. The `NOT EXISTS` condition checks whether an employee is already present in the history table, preventing the insertion of records that already have a matching employee ID.

## **8. Subqueries in UPDATE Statements**

Subqueries can be used in an `UPDATE` statement to determine the values assigned to columns or to specify which records should be updated.

They are useful when an updated value depends on information stored in another table or on an aggregate calculation.

**Example:**

```
UPDATE employees
SET salary = (
    SELECT AVG(e2.salary)
    FROM employees e2
    WHERE e2.department_name = employees.department_name
)
WHERE department_name = 'HR';
```

The subquery calculates the average salary for the department of the employee being updated. The outer `UPDATE` statement uses that calculated value to update the salary of employees in the HR department.

Subqueries can be used in both the `SET` and `WHERE` clauses of an `UPDATE` statement. When a subquery is used to provide a value in the `SET` clause, it must return a single value for each updated row.

## **9. Subqueries in DELETE Statements**

Subqueries can also be used with the `DELETE` statement to identify records that must be removed based on conditions involving other tables.

This is useful when records should be deleted only if certain related information exists or does not exist.

**Example:**

```
DELETE FROM departments
WHERE NOT EXISTS (
    SELECT 1
    FROM employees
    WHERE employees.department_name =
          departments.department_name
);
```

The subquery checks whether employees exist in each department. The `NOT EXISTS` condition identifies departments without employees, and the `DELETE` statement removes those departments from the table.

Care should be taken when using subqueries with `DELETE`, because the operation permanently removes matching records unless the transaction is rolled back.

## **10. Difference Between Subqueries and CTEs**

Subqueries and CTEs are both used to organize complex SQL operations and work with intermediate query results. However, they differ in how the intermediate result is written and referenced.

| Subqueries                                              | CTEs                                                   |
| ------------------------------------------------------- | ------------------------------------------------------ |
| Written inside another SQL statement.                   | Defined using the `WITH` clause.                       |
| Usually enclosed in parentheses.                        | Given a name that can be referenced by the main query. |
| Can be nested inside multiple levels of queries.        | Can be divided into multiple named query sections.     |
| Repeated subqueries may make a query difficult to read. | Help avoid repeating the same query expression.        |
| Suitable for simple and direct query requirements.      | Useful for complex queries and recursive operations.   |

A CTE does not automatically improve query performance compared with a subquery. Performance depends on the database system, query structure and execution plan.

## **11. Important Considerations When Using Subqueries**

- A scalar subquery must return exactly one row and one column when used as a single-value expression.
- A multiple-row subquery should be used with suitable operators such as `IN`, `NOT IN`, `EXISTS` or `NOT EXISTS`.
- A correlated subquery depends on values from the outer query and cannot be executed independently.
- `NOT IN` must be handled carefully when the subquery can return `NULL`.
- A subquery used in the `FROM` clause generally requires an alias.
- Multiple levels of nested subqueries can make SQL statements difficult to maintain.
- CTEs can improve readability, but they do not guarantee faster execution.
- Subqueries in `INSERT`, `UPDATE` and `DELETE` statements should be written carefully to avoid inserting, modifying or deleting unintended records.

Subqueries and CTEs are important SQL features for handling complex data retrieval and manipulation. They allow one query to use the result of another query, making it possible to perform comparisons, filtering, aggregation, existence checks and data modifications. Understanding their types, operators and different usage locations helps in writing structured and effective SQL queries.