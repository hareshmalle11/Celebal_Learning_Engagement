# **SQL Basics**

## **1. SELECT**

**What it does:** Retrieves data from a table. You specify which columns you want to see.

**When to use:** Whenever you need to fetch data from a database, whether it is one column, multiple columns, or all columns.

**Example:** Get employee names and salaries.

```
SELECT name, salary
FROM employees;
```

To retrieve all columns:

```
SELECT *
FROM employees;
```

You can also perform calculations while retrieving data.

```
SELECT name, salary, salary * 12 AS annual_salary
FROM employees;
```

Here, `AS` gives a temporary name to the calculated column.

## **2. WHERE**

**What it does:** Filters individual rows based on a condition.

**When to use:** When you don't want all records and need only specific records matching a condition.

**Example:** Get employees whose salary is greater than 50,000.

```
SELECT *
FROM employees
WHERE salary > 50000;
```

### **Common operators**

| Operator  | Use                   | Example                          |
| --------- | --------------------- | -------------------------------- |
| `=`       | Equal to              | `salary = 50000`                 |
| `<>`      | Not equal to          | `salary <> 50000`                |
| `>`       | Greater than          | `salary > 50000`                 |
| `<`       | Less than             | `salary < 50000`                 |
| `>=`      | Greater than or equal | `salary >= 50000`                |
| `<=`      | Less than or equal    | `salary <= 50000`                |
| `BETWEEN` | Check a range         | `salary BETWEEN 30000 AND 60000` |
| `IN`      | Match multiple values | `department IN ('IT','HR')`      |
| `LIKE`    | Match a pattern       | `name LIKE 'A%'`                 |
| `IS NULL` | Find missing values   | `salary IS NULL`                 |

### **AND and OR**

Use `AND` when all conditions must be satisfied.

```
SELECT *
FROM employees
WHERE department = 'IT'
AND salary > 50000;
```

Use `OR` when at least one condition must be satisfied.

```
SELECT *
FROM employees
WHERE department = 'IT'
OR department = 'HR';
```

### **IN**

Useful when checking a column against multiple possible values.

```
SELECT *
FROM employees
WHERE department IN ('IT', 'HR', 'Sales');
```

This is cleaner than writing multiple `OR` conditions.

### **BETWEEN**

Used to retrieve values within a range. Both endpoints are included.

```
SELECT *
FROM employees
WHERE salary BETWEEN 30000 AND 60000;
```

### **LIKE**

Used for searching text based on patterns.

```
-- Names starting with A
SELECT * FROM employees
WHERE name LIKE 'A%';

-- Names ending with a
SELECT * FROM employees
WHERE name LIKE '%a';

-- Names containing sh
SELECT * FROM employees
WHERE name LIKE '%sh%';

-- Exactly three characters
SELECT * FROM employees
WHERE name LIKE '___';
```

`%` represents any number of characters, while `_` represents exactly one character.

### **NULL**

NULL represents a missing or unknown value.

```
SELECT *
FROM employees
WHERE department IS NULL;
```

To find records where a value exists:

```
SELECT *
FROM employees
WHERE department IS NOT NULL;
```

Remember: use `IS NULL`, not `= NULL`.

## **3. ORDER BY**

**What it does:** Sorts the retrieved records based on one or more columns.

**When to use:** When you need results in a particular order, such as highest salary first, newest records first, or names alphabetically.

### **ASC – Ascending order**

```
SELECT *
FROM employees
ORDER BY salary ASC;
```

Returns employees from lowest salary to highest salary.

### **DESC – Descending order**

```
SELECT *
FROM employees
ORDER BY salary DESC;
```

Returns employees from highest salary to lowest salary.

### **Sorting using multiple columns**

```
SELECT *
FROM employees
ORDER BY department ASC, salary DESC;
```

First sorts departments alphabetically. Within each department, employees are sorted by salary from highest to lowest.

**Important:** If you don't specify ASC or DESC, SQL uses ASC by default. Without `ORDER BY`, the database does not guarantee the order of results.

## **4. GROUP BY**

**What it does:** Combines rows having the same values into groups. It is commonly used with aggregate functions.

**When to use:** When you need summarized information instead of individual records.

For example:

- Number of employees in each department.
- Average salary in each department.
- Total sales for each product.
- Number of orders placed by each customer.

### **Example 1: Count employees in each department**

```
SELECT department, COUNT(*) AS total_employees
FROM employees
GROUP BY department;
```

SQL groups employees based on department and counts the employees in each group.

### **Example 2: Average salary by department**

```
SELECT department, AVG(salary) AS average_salary
FROM employees
GROUP BY department;
```

### **Example 3: Multiple aggregate functions**

```
SELECT
    department,
    COUNT(*) AS total_employees,
    SUM(salary) AS total_salary,
    AVG(salary) AS average_salary,
    MAX(salary) AS highest_salary,
    MIN(salary) AS lowest_salary
FROM employees
GROUP BY department;
```

### **GROUP BY multiple columns**

Use this when you need groups based on combinations of columns.

```
SELECT department, city, COUNT(*) AS total
FROM employees
GROUP BY department, city;
```

This gives the employee count for each department-city combination.

### **Aggregate functions used with GROUP BY**

| Function  | What it does        |
| --------- | ------------------- |
| `COUNT()` | Counts records      |
| `SUM()`   | Calculates total    |
| `AVG()`   | Calculates average  |
| `MIN()`   | Finds minimum value |
| `MAX()`   | Finds maximum value |

**Important:** If you select a column without using an aggregate function, that column generally needs to be included in `GROUP BY`.

## **5. HAVING**

**What it does:** Filters groups created by `GROUP BY`.

**When to use:** When your condition depends on an aggregate result, such as departments having more than 5 employees or products with total sales above a particular amount.

### **Example 1: Departments having more than 5 employees**

```
SELECT department, COUNT(*) AS total_employees
FROM employees
GROUP BY department
HAVING COUNT(*) > 5;
```

### **Example 2: Departments with average salary above 50,000**

```
SELECT department, AVG(salary) AS average_salary
FROM employees
GROUP BY department
HAVING AVG(salary) > 50000;
```

### **Example 3: Using WHERE and HAVING together**

```
SELECT department, AVG(salary) AS average_salary
FROM employees
WHERE city = 'Hyderabad'
GROUP BY department
HAVING AVG(salary) > 50000;
```

Here:

1. WHERE selects employees from Hyderabad.
2. GROUP BY groups them by department.
3. AVG calculates the average salary.
4. HAVING keeps departments with an average above 50,000.

## **6. DISTINCT**

**What it does:** Removes duplicate rows from the result and returns unique values.

**When to use:** When you want to know which unique values exist in a column, such as unique cities, departments, product categories, or customer IDs.

### **Example 1: Get unique departments**

```
SELECT DISTINCT department
FROM employees;
```

Even if 100 employees belong to IT, IT appears only once.

### **Example 2: Unique department and city combinations**

```
SELECT DISTINCT department, city
FROM employees;
```

Returns unique combinations of department and city.

### **Example 3: Count unique departments**

```
SELECT COUNT(DISTINCT department)
FROM employees;
```

Returns the number of distinct non-NULL departments.

## **7. WHERE vs HAVING vs GROUP BY**

| Clause   | Purpose                 | Example use                            |
| -------- | ----------------------- | -------------------------------------- |
| WHERE    | Filters individual rows | Employees earning above 50,000         |
| GROUP BY | Creates groups          | Employees grouped by department        |
| HAVING   | Filters grouped results | Departments with more than 5 employees |

## **8. Complete example**

Suppose you need to find departments having more than two employees, where only employees earning above 30,000 should be considered. Display the departments with the highest average salary first.

```
SELECT
    department,
    COUNT(*) AS total_employees,
    AVG(salary) AS average_salary
FROM employees
WHERE salary > 30000
GROUP BY department
HAVING COUNT(*) > 2
ORDER BY average_salary DESC;
```

This combines the main SQL clauses:

1. `SELECT` – chooses the output columns.
2. `FROM` – specifies the table.
3. `WHERE` – filters individual employees.
4. `GROUP BY` – groups employees by department.
5. `HAVING` – filters departments based on employee count.
6. `ORDER BY` – sorts the final result.

## **9. Logical execution order**

SQL logically processes these clauses in the following order:

| Order | Clause   | Purpose                |
| ----- | -------- | ---------------------- |
| 1     | FROM     | Identifies the table   |
| 2     | WHERE    | Filters rows           |
| 3     | GROUP BY | Creates groups         |
| 4     | HAVING   | Filters groups         |
| 5     | SELECT   | Chooses output columns |
| 6     | DISTINCT | Removes duplicates     |
| 7     | ORDER BY | Sorts results          |
| 8     | LIMIT    | Restricts result count |

This is the logical processing order, not necessarily the actual physical execution order chosen by the database.