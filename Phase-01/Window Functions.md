# **SQL Window Functions — Complete Beginner-to-Advanced Masterclass**



1. **Foundation** — What window functions are and why GROUP BY isn't enough.
2. **Window syntax** — OVER, PARTITION BY, ORDER BY.
3. **Aggregate window functions** — SUM, COUNT, AVG, MIN, MAX.
4. **Ranking functions** — ROW_NUMBER, RANK, DENSE_RANK, NTILE.
5. **Window frames** — ROWS, RANGE, CURRENT ROW, PRECEDING, FOLLOWING.
6. **Value functions** — LAG, LEAD, FIRST_VALUE, LAST_VALUE.
7. **Advanced analytics** — Running totals, moving averages, comparisons, deduplication, gaps and islands.
8. **SQL execution order and limitations** — WHERE, GROUP BY, HAVING, subqueries and CTEs.
9. **Real data-engineering problems** — Business scenarios, interview questions and practice.

Let's start with the most important concept.

## **1. What exactly are SQL Window Functions?**

Imagine you work for an e-commerce company.

The company stores every customer order in a table called `orders`.

| Order ID | Product | Sales |
| -------- | ------- | ----- |
| 1        | Laptop  | 50000 |
| 2        | Mobile  | 20000 |
| 3        | Laptop  | 30000 |
| 4        | Mobile  | 15000 |
| 5        | Tablet  | 10000 |

Your manager asks:

"Find the total sales for each product."

You can solve this using `GROUP BY`.

```
SELECT
    product,
    SUM(sales) AS total_sales
FROM orders
GROUP BY product;
```

Output:

| Product | Total sales |
| ------- | ----------- |
| Laptop  | 80000       |
| Mobile  | 35000       |
| Tablet  | 10000       |

This works perfectly.

But now your manager asks:

"Show me the total sales for each product, but also show every individual order ID and its sales."

Here comes the problem.

`GROUP BY` combines multiple rows into fewer rows. It changes the granularity of the result.

You started with five orders. You now have three product-level rows.

You lost the individual order details.

### **1.1 How do window functions solve this?**

Instead of grouping the rows together, a window function calculates a result across related rows while retaining the original rows.

```
SELECT
    order_id,
    product,
    sales,
    SUM(sales) OVER (
        PARTITION BY product
    ) AS total_product_sales
FROM orders;
```

Output:

| Order ID | Product | Sales | Total product sales |
| -------- | ------- | ----- | ------------------- |
| 1        | Laptop  | 50000 | 80000               |
| 2        | Mobile  | 20000 | 35000               |
| 3        | Laptop  | 30000 | 80000               |
| 4        | Mobile  | 15000 | 35000               |
| 5        | Tablet  | 10000 | 10000               |

Notice something important:

- We still have five rows.
- Every order is preserved.
- Laptop's total is calculated as 80,000.
- Mobile's total is calculated as 35,000.
- The calculation is repeated for every row belonging to that product.

This is the central idea of window functions.

**A window function performs a calculation across a set of related rows without collapsing those rows into one result row.**

### **1.2 GROUP BY vs Window Functions — never confuse them**

| Feature                           | GROUP BY     | Window function |
| --------------------------------- | ------------ | --------------- |
| Combines rows                     | Yes          | No              |
| Preserves individual rows         | No           | Yes             |
| Performs SUM, AVG, COUNT          | Yes          | Yes             |
| Supports ranking                  | No           | Yes             |
| Supports previous/next row access | No           | Yes             |
| Supports running calculations     | Not directly | Yes             |

Think of it this way:

- `GROUP BY` → Combine rows and calculate.
- `PARTITION BY` → Divide rows into groups, calculate, but preserve rows.
- `ORDER BY` inside `OVER` → Decide the sequence of rows.
- Frame → Decide which particular rows participate in the calculation.

This is the foundation. If you understand these four ideas, the remaining functions become much easier.

## **2. Understanding the complete window-function syntax**

Look at this query:

```
SELECT
    order_id,
    product,
    sales,

    SUM(sales) OVER (
        PARTITION BY product
        ORDER BY order_date
        ROWS BETWEEN UNBOUNDED PRECEDING
                 AND CURRENT ROW
    ) AS running_total

FROM orders;
```

There are two major components.

**Component 1: The function**

```
SUM(sales)
```

What calculation do you want?

**Component 2: The OVER clause**

```
OVER (
    PARTITION BY product
    ORDER BY order_date
    ROWS BETWEEN UNBOUNDED PRECEDING
             AND CURRENT ROW
)
```

Which rows should participate in the calculation?

Let's understand each part.

### **2.1 OVER — the most important keyword**

`OVER` tells SQL that you are defining a window for a window function.

Without it:

```
SELECT SUM(sales)
FROM orders;
```

You get one aggregated result.

With it:

```
SELECT
    sales,
    SUM(sales) OVER () AS total_sales
FROM orders;
```

You get every original row, with the overall total repeated.

**Remember:** `OVER()` with nothing inside means the entire result set is one window.

### **2.2 PARTITION BY — divide data into groups**

Imagine these records:

| Employee | Department | Salary |
| -------- | ---------- | ------ |
| A        | IT         | 50000  |
| B        | IT         | 60000  |
| C        | HR         | 40000  |
| D        | HR         | 45000  |
| E        | Finance    | 55000  |

Your requirement:

Find the total salary of each department while retaining each employee.

```
SELECT
    employee,
    department,
    salary,
    SUM(salary) OVER (
        PARTITION BY department
    ) AS department_salary
FROM employees;
```

Output:

| Employee | Department | Salary | Department salary |
| -------- | ---------- | ------ | ----------------- |
| A        | IT         | 50000  | 110000            |
| B        | IT         | 60000  | 110000            |
| C        | HR         | 40000  | 85000             |
| D        | HR         | 45000  | 85000             |
| E        | Finance    | 55000  | 55000             |

What did SQL do?

1. Created an IT partition.
2. Created an HR partition.
3. Created a Finance partition.
4. Calculated each department's total separately.
5. Attached that result to every employee in that department.

You can partition using multiple columns too:

```
SUM(sales) OVER (
    PARTITION BY product, order_status
)
```

This creates groups based on each unique combination of product and order status.

For example:

- Laptop + Delivered
- Laptop + Shipped
- Mobile + Delivered
- Mobile + Shipped

**Important:** `PARTITION BY` does not physically create separate tables. It logically divides the rows for the calculation.

### **2.3 ORDER BY — arrange rows inside the window**

Suppose you want to rank employees based on their salary.

```
SELECT
    employee,
    salary,
    RANK() OVER (
        ORDER BY salary DESC
    ) AS salary_rank
FROM employees;
```

`DESC` means highest to lowest.

`ASC` means lowest to highest.

If you use:

```
PARTITION BY department
ORDER BY salary DESC
```

SQL ranks employees separately inside each department.

One important distinction:

The `ORDER BY` inside `OVER()` determines the calculation sequence. It does not necessarily guarantee the final displayed result order. For that, use an outer `ORDER BY`.

### **2.4 FRAME — select a smaller group of rows**

This is where window functions become powerful.

Imagine sales over five months:

| Month    | Sales |
| -------- | ----- |
| January  | 10    |
| February | 20    |
| March    | 30    |
| April    | 40    |
| May      | 50    |

Suppose you want a running total.

For January, calculate January.

For February, calculate January + February.

For March, calculate January + February + March.

SQL:

```
SELECT
    month,
    sales,
    SUM(sales) OVER (
        ORDER BY month
        ROWS BETWEEN UNBOUNDED PRECEDING
                 AND CURRENT ROW
    ) AS running_total
FROM monthly_sales;
```

Output:

| Month    | Sales | Running total |
| -------- | ----- | ------------- |
| January  | 10    | 10            |
| February | 20    | 30            |
| March    | 30    | 60            |
| April    | 40    | 100           |
| May      | 50    | 150           |

Now understand the frame:

- `ROWS` → Define the frame using physical row positions.
- `BETWEEN` → Define the starting and ending boundaries.
- `UNBOUNDED PRECEDING` → Start from the first row of the window.
- `CURRENT ROW` → End at the current row.

The frame moves as SQL processes each row.

#### **All important frame boundaries**

| Boundary              | Meaning                   |
| --------------------- | ------------------------- |
| `UNBOUNDED PRECEDING` | First row in the window   |
| `N PRECEDING`         | N rows before current row |
| `CURRENT ROW`         | Current row               |
| `N FOLLOWING`         | N rows after current row  |
| `UNBOUNDED FOLLOWING` | Last row in the window    |

Let's understand the common combinations.

**A. Running total**

```
ROWS BETWEEN UNBOUNDED PRECEDING
         AND CURRENT ROW
```

Everything from the beginning up to the current row.

**B. Moving forward**

```
ROWS BETWEEN CURRENT ROW
         AND 2 FOLLOWING
```

Current row plus the next two rows.

**C. Previous two rows plus current**

```
ROWS BETWEEN 2 PRECEDING
         AND CURRENT ROW
```

Three rows, if two previous rows exist.

**D. Previous and next row**

```
ROWS BETWEEN 1 PRECEDING
         AND 1 FOLLOWING
```

Previous row + current row + next row.

**E. Entire window**

```
ROWS BETWEEN UNBOUNDED PRECEDING
         AND UNBOUNDED FOLLOWING
```

All rows in the current partition, regardless of the current position.

**A very important distinction: ROWS vs RANGE**

- `ROWS` counts physical rows.
- `RANGE` considers ordering values and their peers (rows tied on the ordering value).

For example, if two employees have the same salary, a RANGE-based frame can include both together, whereas a ROWS-based frame can distinguish their physical positions.

The uploaded course focuses primarily on ROWS. RANGE has additional behavior that depends on the SQL database.

Also, many databases have a default frame when you specify `ORDER BY` with an aggregate window function. Commonly, this is an unbounded preceding to current-row frame, using RANGE semantics. Do not assume the default is identical across all SQL engines. Explicitly writing the frame is safer.

## **3. Aggregate Window Functions**

These are the same aggregate functions you already know, but instead of collapsing rows, they calculate values over a window.

There are five important functions.

### **3.1 SUM() — total of values**

```
SUM(sales) OVER (
    PARTITION BY product
)
```

Use cases:

- Total sales per product.
- Total salary per department.
- Customer lifetime sales.
- Running revenue.

### **3.2 COUNT() — count rows**

```
COUNT(*) OVER (
    PARTITION BY department
)
```

Find the number of employees in each department while keeping every employee.

You can also count non-NULL values in a column:

```
COUNT(bonus) OVER (
    PARTITION BY department
)
```

`COUNT(*)` counts rows; `COUNT(bonus)` ignores NULL bonuses.

### **3.3 AVG() — average**

```
AVG(salary) OVER (
    PARTITION BY department
)
```

Find each department's average salary.

### **3.4 MIN() — minimum**

```
MIN(salary) OVER (
    PARTITION BY department
)
```

Find the lowest salary in each department.

### **3.5 MAX() — maximum**

```
MAX(salary) OVER (
    PARTITION BY department
)
```

Find the highest salary in each department.

### **Practical example: Compare employee salary with department average**

```
SELECT
    employee,
    department,
    salary,

    AVG(salary) OVER (
        PARTITION BY department
    ) AS department_avg,

    salary - AVG(salary) OVER (
        PARTITION BY department
    ) AS difference

FROM employees;
```

This is a very useful analytical pattern.

You can see which employees earn above or below their department average without losing individual employee details.

### **3.6 Running total vs normal total**

These two queries are different:

```
-- Total for the entire department
SUM(sales) OVER (
    PARTITION BY department
)
```

```
-- Running total within the department
SUM(sales) OVER (
    PARTITION BY department
    ORDER BY order_date, order_id
    ROWS BETWEEN UNBOUNDED PRECEDING
             AND CURRENT ROW
)
```

The first gives the same total on every row in the department.

The second increases as you move through the ordered rows.

**Remember:** SUM doesn't automatically mean running total. The frame and ordering determine the behavior.

## **4. Ranking Window Functions**

Ranking functions answer questions like:

- Who is the highest-paid employee?
- What are the top five products?
- Which customer ranks first in sales?
- Who are the top three performers in each department?

Your uploaded course covers six ranking functions.

We will first understand the four integer-based functions and then the two percentage-based functions.

### **4.1 ROW_NUMBER()**

Gives every row a unique sequential number.

```
SELECT
    employee,
    salary,
    ROW_NUMBER() OVER (
        ORDER BY salary DESC
    ) AS row_num
FROM employees;
```

Suppose the salaries are:

| Employee | Salary | ROW_NUMBER |
| -------- | ------ | ---------- |
| A        | 90000  | 1          |
| B        | 80000  | 2          |
| C        | 80000  | 3          |
| D        | 60000  | 4          |
| E        | 50000  | 5          |

Notice that B and C have identical salaries, but receive different numbers.

ROW_NUMBER doesn't assign the same number to ties.

**Real-world use: Removing duplicate records.**

Suppose a customer table has duplicate records.

You want to keep the latest record for each customer.

```
WITH ranked AS (
    SELECT
        *,
        ROW_NUMBER() OVER (
            PARTITION BY customer_id
            ORDER BY updated_at DESC, record_id DESC
        ) AS rn
    FROM customers
)
SELECT *
FROM ranked
WHERE rn = 1;
```

What happens?

1. Divide records by customer ID.
2. Sort each customer’s records from newest to oldest.
3. Give the newest record number 1.
4. Keep only row number 1.

This is one of the most important SQL techniques for data engineers.

### **4.2 RANK()**

Assigns the same rank to tied values, but leaves gaps.

```
RANK() OVER (
    ORDER BY salary DESC
)
```

| Salary | RANK |
| ------ | ---- |
| 90000  | 1    |
| 80000  | 2    |
| 80000  | 2    |
| 60000  | 4    |
| 50000  | 5    |

Why is the next rank 4?

Because two rows share rank 2. SQL uses the actual position of the next row, so rank 3 is skipped.

### **4.3 DENSE_RANK()**

Also gives the same rank to tied values, but doesn't leave gaps.

```
DENSE_RANK() OVER (
    ORDER BY salary DESC
)
```

| Salary | DENSE_RANK |
| ------ | ---------- |
| 90000  | 1          |
| 80000  | 2          |
| 80000  | 2          |
| 60000  | 3          |
| 50000  | 4          |

### **The most important comparison**

**Remember these three forever**

| Salary | ROW_NUMBER | RANK | DENSE_RANK |
| ------ | ---------- | ---- | ---------- |
| 100    | 1          | 1    | 1          |
| 90     | 2          | 2    | 2          |
| 90     | 3          | 2    | 2          |
| 80     | 4          | 4    | 3          |
| 70     | 5          | 5    | 4          |

- ROW_NUMBER → Unique numbers.
- RANK → Ties share rank, gaps appear.
- DENSE_RANK → Ties share rank, no gaps.

### **When should you use each?**

| Requirement                                 | Function   |
| ------------------------------------------- | ---------- |
| Keep exactly one latest record per customer | ROW_NUMBER |
| Find top three positions, including ties    | RANK       |
| Rank distinct salary levels without gaps    | DENSE_RANK |
| Generate sequential row IDs within a group  | ROW_NUMBER |

### **4.4 NTILE(n)**

This function divides rows into approximately equal-sized buckets.

Imagine you have 10 customers and want to divide them into four groups based on sales.

```
NTILE(4) OVER (
    ORDER BY total_sales DESC
) AS sales_bucket
```

Output:

| Customer | Sales  | Bucket |
| -------- | ------ | ------ |
| A        | 100000 | 1      |
| B        | 90000  | 1      |
| C        | 80000  | 1      |
| D        | 70000  | 2      |
| E        | 60000  | 2      |
| F        | 50000  | 2      |
| G        | 40000  | 3      |
| H        | 30000  | 3      |
| I        | 20000  | 4      |
| J        | 10000  | 4      |

For 10 rows and four buckets, the first two buckets receive three rows each, and the last two receive two rows each.

Larger buckets come first.

**Business applications:**

- Customer segmentation.
- High, medium and low sales groups.
- Dividing employees into performance groups.
- Splitting data into batches for ETL processing and load distribution.

Remember: NTILE does not guarantee equal sales ranges. It distributes the number of rows, not the numerical value ranges.&#x20;

The Ultimate SQL Window Functions Course  Complete End-to-End Guide.txt

The Ultimate SQL Window Functions Course  Complete End-to-End Guide.txt



### **4.5 CUME_DIST()**

Full name: Cumulative Distribution.

It tells you the proportion of rows at or before the current row's position in the ordered window.

Formula:

\\[ CUME\\\_DIST = \frac{\text{Number of rows up to current peer group}}{\text{Total rows}} \\]

Example with sales ordered from highest to lowest:

| Sales | CUME_DIST |
| ----- | --------- |
| 100   | 0.20      |
| 80    | 0.60      |
| 80    | 0.60      |
| 50    | 0.80      |
| 30    | 1.00      |

Notice that the two 80s share the same value. CUME_DIST accounts for the last position of the peer group.

The output is between 0 and 1.

To display percentages, multiply by 100.

### **4.6 PERCENT_RANK()**

Calculates the relative ranking position of a row.

Formula:

\\[ PERCENT\\\_RANK = \frac{RANK-1}{N-1} \\]

Where:

- `RANK` = ranking position.
- `N` = total number of rows in the partition.

Example:

| Sales | PERCENT_RANK |
| ----- | ------------ |
| 100   | 0.00         |
| 80    | 0.25         |
| 80    | 0.25         |
| 50    | 0.75         |
| 30    | 1.00         |

The important difference:

- CUME_DIST uses the last position of tied rows.
- PERCENT_RANK uses the first rank position of tied rows.

Both produce values between 0 and 1, but they measure different things.&#x20;

The Ultimate SQL Window Functions Course  Complete End-to-End Guide.txt

The Ultimate SQL Window Functions Course  Complete End-to-End Guide.txt



## **5. Value / Analytic Window Functions**

These functions are especially useful in data analysis because they allow you to access values from other rows without complicated self-joins.

Your course covers four functions:

1. LAG
2. LEAD
3. FIRST_VALUE
4. LAST_VALUE

Let's understand each one.

### **5.1 LAG() — access a previous row**

Imagine monthly sales:

| Month    | Sales |
| -------- | ----- |
| January  | 100   |
| February | 150   |
| March    | 120   |
| April    | 200   |

You want to compare each month's sales with the previous month.

```
SELECT
    month,
    sales,
    LAG(sales) OVER (
        ORDER BY month
    ) AS previous_month_sales
FROM monthly_sales;
```

Output:

| Month    | Sales | Previous month |
| -------- | ----- | -------------- |
| January  | 100   | NULL           |
| February | 150   | 100            |
| March    | 120   | 150            |
| April    | 200   | 120            |

Why NULL for January?

There is no previous row.

Syntax:

```
LAG(expression, offset, default_value)
OVER (
    PARTITION BY ...
    ORDER BY ...
)
```

- Expression: What value should be retrieved?
- Offset: How many rows backward?
- Default: What should be returned if the requested row doesn't exist?

Examples:

```
LAG(sales, 1, 0) OVER (
    ORDER BY month
)
```

Previous row, with 0 instead of NULL when unavailable.

```
LAG(sales, 2) OVER (
    ORDER BY month
)
```

Two rows backward.

### **5.2 LEAD() — access a next row**

LEAD is the opposite of LAG.

```
SELECT
    month,
    sales,
    LEAD(sales) OVER (
        ORDER BY month
    ) AS next_month_sales
FROM monthly_sales;
```

Output:

| Month    | Sales | Next month |
| -------- | ----- | ---------- |
| January  | 100   | 150        |
| February | 150   | 120        |
| March    | 120   | 200        |
| April    | 200   | NULL       |

Use cases:

- Compare current sales with next month's sales.
- Find the next transaction.
- Identify the next status change.
- Calculate the time until the next event.

### **5.3 FIRST_VALUE() — retrieve the first value**

Suppose you want every employee to see the highest salary in their department.

```
SELECT
    employee,
    department,
    salary,
    FIRST_VALUE(salary) OVER (
        PARTITION BY department
        ORDER BY salary DESC
        ROWS BETWEEN UNBOUNDED PRECEDING
                 AND UNBOUNDED FOLLOWING
    ) AS highest_salary
FROM employees;
```

This retrieves the first salary in the ordered partition.

### **5.4 LAST_VALUE() — retrieve the last value**

```
SELECT
    employee,
    department,
    salary,
    LAST_VALUE(salary) OVER (
        PARTITION BY department
        ORDER BY salary DESC
        ROWS BETWEEN UNBOUNDED PRECEDING
                 AND UNBOUNDED FOLLOWING
    ) AS lowest_salary
FROM employees;
```

Why did we explicitly define the frame?

Because `LAST_VALUE()` works relative to the current window frame, not necessarily the entire partition.

If you omit the frame, the default frame in many databases ends at the current row or its peers. Consequently, LAST_VALUE might return the current row's value rather than the last value in the whole partition.

This is a very common interview mistake.



The Ultimate SQL Window Functions Course  Complete End-to-End Guide.txt

The Ultimate SQL Window Functions Course  Complete End-to-End Guide.txt



### **The four value functions — memory trick**

# **LAG**

Look backward

Previous row

# **LEAD**

Look forward

Next row

# **FIRST_VALUE**

First value

Beginning of frame

# **LAST_VALUE**

Last value

End of frame

## **6. Advanced real-world applications**

Now let's move beyond understanding individual functions. This is where you start thinking like a data analyst or data engineer.

### **6.1 Running total**

**Business question:** How much revenue has the company generated cumulatively over time?

```
SELECT
    order_date,
    sales,
    SUM(sales) OVER (
        ORDER BY order_date, order_id
        ROWS BETWEEN UNBOUNDED PRECEDING
                 AND CURRENT ROW
    ) AS cumulative_sales
FROM orders;
```

Applications:

- Cumulative revenue.
- Cumulative number of customers.
- Total transactions up to a particular date.
- Progressive inventory calculations.

### **6.2 Moving average**

**Business question:** What is the average sales value across the current month and previous two months?

```
SELECT
    month,
    sales,
    AVG(sales) OVER (
        ORDER BY month
        ROWS BETWEEN 2 PRECEDING
                 AND CURRENT ROW
    ) AS moving_average
FROM monthly_sales;
```

For March, SQL calculates:

\\[ \frac{January+February+March}{3} \\]

For April:

\\[ \frac{February+March+April}{3} \\]

This is called a three-period moving average.

Applications:

- Sales trend analysis.
- Website traffic monitoring.
- Stock movement analysis.
- Smoothing fluctuations in business metrics.

### **6.3 Top N records per group**

**Business question:** Find the top three highest-paid employees in every department.

```
WITH ranked_employees AS (
    SELECT
        employee,
        department,
        salary,

        ROW_NUMBER() OVER (
            PARTITION BY department
            ORDER BY salary DESC, employee
        ) AS rn

    FROM employees
)
SELECT *
FROM ranked_employees
WHERE rn <= 3;
```

This is called Top N per group.

Understand the logic:

- PARTITION BY creates one group per department.
- ORDER BY ranks employees by salary.
- ROW_NUMBER generates sequential numbers.
- The outer query selects the first three.

If you want to include all employees tied at the third position, use `RANK()` instead, and be aware that it may return more than three employees.

### **6.4 Find duplicate records**

**Business question:** Identify duplicate customer records.

```
SELECT
    *,
    ROW_NUMBER() OVER (
        PARTITION BY customer_email
        ORDER BY updated_at DESC
    ) AS rn
FROM customers;
```

- `rn = 1` → Latest record for that email.
- `rn > 1` → Other records for that email.

You can use a CTE to isolate duplicates:

```
WITH duplicate_records AS (
    SELECT
        *,
        ROW_NUMBER() OVER (
            PARTITION BY customer_email
            ORDER BY updated_at DESC
        ) AS rn
    FROM customers
)
SELECT *
FROM duplicate_records
WHERE rn > 1;
```

This is extremely useful in ETL pipelines when incoming data contains repeated records.

### **6.5 Month-over-month growth**

**Business question:** Did our revenue increase or decrease compared with the previous month?

```
WITH monthly AS (
    SELECT
        DATE_TRUNC('month', order_date) AS month,
        SUM(sales) AS current_sales
    FROM orders
    GROUP BY DATE_TRUNC('month', order_date)
),
comparison AS (
    SELECT
        month,
        current_sales,
        LAG(current_sales) OVER (
            ORDER BY month
        ) AS previous_sales
    FROM monthly
)
SELECT
    month,
    current_sales,
    previous_sales,
    current_sales - previous_sales AS difference,
    100.0 * (current_sales - previous_sales)
        / NULLIF(previous_sales, 0) AS growth_percentage
FROM comparison;
```

Example:

| Month    | Current | Previous | Difference | Growth |
| -------- | ------- | -------- | ---------- | ------ |
| January  | 100     | NULL     | NULL       | NULL   |
| February | 150     | 100      | +50        | +50%   |
| March    | 120     | 150      | -30        | -20%   |

Formula:

\\[ Growth\\% = \frac{Current-Previous}{Previous}\times100 \\]

Notice `NULLIF(previous_sales, 0)`. It prevents division by zero.

The uploaded course demonstrates this same analytical approach using LAG and monthly aggregation.&#x20;

The Ultimate SQL Window Functions Course  Complete End-to-End Guide.txt



### **6.6 Customer retention and purchase gaps**

**Business question:** How many days pass between a customer's consecutive purchases?

```
WITH customer_orders AS (
    SELECT
        customer_id,
        order_date,

        LEAD(order_date) OVER (
            PARTITION BY customer_id
            ORDER BY order_date
        ) AS next_order_date

    FROM orders
)
SELECT
    customer_id,
    order_date,
    next_order_date,
    DATEDIFF(day, order_date, next_order_date) AS days_until_next_order
FROM customer_orders;
```

`DATEDIFF` syntax varies by database. The example uses SQL Server syntax.

Why use LEAD?

Because we need the next order date in the same row as the current order date.

You can then calculate the average gap between purchases per customer.

Applications:

- Customer loyalty.
- Customer retention.
- Identifying inactive customers.
- Purchase frequency.
- Predicting customer behavior.

The Ultimate SQL Window Functions Course  Complete End-to-End Guide.txt

### **6.7 Compare current value with the highest and lowest value**

**Business question:** How far is each product's sales from its highest sales?

```
SELECT
    product,
    sales,

    FIRST_VALUE(sales) OVER (
        PARTITION BY product
        ORDER BY sales DESC
        ROWS BETWEEN UNBOUNDED PRECEDING
                 AND UNBOUNDED FOLLOWING
    ) AS highest_sales,

    LAST_VALUE(sales) OVER (
        PARTITION BY product
        ORDER BY sales DESC
        ROWS BETWEEN UNBOUNDED PRECEDING
                 AND UNBOUNDED FOLLOWING
    ) AS lowest_sales

FROM orders;
```

Now you can calculate:

```
sales - lowest_sales
```

Or:

```
highest_sales - sales
```

This is useful for performance comparisons and identifying the gap between current and extreme values.

## **7. SQL Window Function Rules and Limitations**

These are extremely important for interviews and practical work.

### **Rule 1: Where can you use window functions?**

Generally, you can use window functions in:

- SELECT
- ORDER BY

You cannot directly use them in:

- WHERE
- GROUP BY
- HAVING

For example, this is invalid:

```
SELECT *
FROM employees
WHERE ROW_NUMBER() OVER (
    ORDER BY salary DESC
) <= 3;
```

Why?

Because SQL evaluates WHERE before calculating window functions.

**Solution: Use a CTE or subquery.**

```
WITH ranked AS (
    SELECT
        *,
        ROW_NUMBER() OVER (
            ORDER BY salary DESC
        ) AS rn
    FROM employees
)
SELECT *
FROM ranked
WHERE rn <= 3;
```

### **Rule 2: You cannot directly nest window functions**

This is invalid:

```
SUM(
    ROW_NUMBER() OVER (
        ORDER BY sales
    )
) OVER ();
```

You cannot directly place one window function inside another.

Instead, calculate the first window result in a CTE or subquery and then calculate the next one.

### **Rule 3: WHERE filtering happens before window calculations**

Consider:

```
SELECT
    product,
    sales,
    SUM(sales) OVER (
        PARTITION BY product
    ) AS total_sales
FROM orders
WHERE order_status = 'Delivered';
```

SQL first removes non-delivered orders.

Then it calculates the window totals using only delivered orders.

This is important because the result changes depending on where you apply filtering.

### **Rule 4: GROUP BY and window functions can work together**

You can combine them.

For example, rank customers based on their total sales:

```
SELECT
    customer_id,
    SUM(sales) AS total_sales,

    RANK() OVER (
        ORDER BY SUM(sales) DESC
    ) AS customer_rank

FROM orders
GROUP BY customer_id;
```

How does this work?

1. GROUP BY calculates total sales for each customer.
2. The window function ranks the resulting customer-level rows.
3. The output contains each customer's total and rank.

You are ranking the grouped results, not the original individual orders.

The window function must operate on expressions valid at the grouped level.&#x20;

The Ultimate SQL Window Functions Course  Complete End-to-End Guide.txt



### **7.1 Understand SQL logical execution order**

This is one of the most important concepts for understanding window-function limitations.

## **SQL logical execution order**

1. **FROM / JOIN**

   Identify source tables and combine them.
2. **WHERE**

   Filter individual rows.
3. **GROUP BY**

   Create groups.
4. **HAVING**

   Filter aggregated groups.
5. **SELECT**

   Calculate selected expressions and window functions.
6. **DISTINCT**

   Remove duplicate output rows.
7. **ORDER BY**

   Sort final output.
8. **LIMIT / OFFSET**

   Restrict the final result (or the dialect's equivalent).

This explains why a window-function result cannot be directly referenced in WHERE: it doesn't exist yet at that stage.

One more distinction: this is the logical processing order, not a guarantee of the database's physical execution plan.

## **8. Quick reference — all functions at a glance**

| Function     | What it does              | Typical use            |
| ------------ | ------------------------- | ---------------------- |
| SUM          | Adds values               | Total sales            |
| COUNT        | Counts rows/values        | Number of orders       |
| AVG          | Calculates average        | Department average     |
| MIN          | Finds minimum             | Lowest salary          |
| MAX          | Finds maximum             | Highest salary         |
| ROW_NUMBER   | Unique sequence           | Deduplication          |
| RANK         | Ranking with gaps         | Competition ranking    |
| DENSE_RANK   | Ranking without gaps      | Distinct salary ranks  |
| NTILE        | Divides rows into buckets | Segmentation           |
| CUME_DIST    | Cumulative distribution   | Distribution analysis  |
| PERCENT_RANK | Relative rank             | Relative positioning   |
| LAG          | Previous row              | Previous month's sales |
| LEAD         | Next row                  | Next purchase date     |
| FIRST_VALUE  | First value in frame      | Highest ordered value  |
| LAST_VALUE   | Last value in frame       | Lowest ordered value   |

## **9. The most important patterns to recognize**

When you encounter a SQL problem, identify the requirement before choosing the function.

| Problem wording                             | Think about               |
| ------------------------------------------- | ------------------------- |
| Total for each department, retain employees | SUM + PARTITION BY        |
| Running total                               | SUM + ORDER BY + frame    |
| Average of last three rows                  | AVG + frame               |
| Unique ranking                              | ROW_NUMBER                |
| Ranking with ties and gaps                  | RANK                      |
| Ranking without gaps                        | DENSE_RANK                |
| Divide into four groups                     | NTILE(4)                  |
| Top three per department                    | ROW_NUMBER + PARTITION BY |
| Previous month's sales                      | LAG                       |
| Next transaction                            | LEAD                      |
| First value                                 | FIRST_VALUE               |
| Last value                                  | LAST_VALUE                |
| Percentage distribution                     | CUME_DIST                 |
| Relative rank                               | PERCENT_RANK              |
| Remove duplicate records                    | ROW_NUMBER + CTE          |

## **10. Important SQL dialect differences**

Your uploaded course uses SQL Server-style examples. Since you will work with Databricks and Spark SQL too, remember that not every SQL dialect has identical syntax.

| Feature                  | SQL Server                  | Databricks SQL         |
| ------------------------ | --------------------------- | ---------------------- |
| ROW_NUMBER               | Supported                   | Supported              |
| RANK / DENSE_RANK        | Supported                   | Supported              |
| LAG / LEAD               | Supported                   | Supported              |
| FIRST_VALUE / LAST_VALUE | Supported                   | Supported              |
| NTILE                    | Supported                   | Supported              |
| DATE_TRUNC               | Different syntax            | Supported              |
| DATEDIFF                 | `DATEDIFF(day, start, end)` | `DATEDIFF(end, start)` |
| QUALIFY                  | Not supported               | Supported              |

`QUALIFY` is especially useful where available because it filters after window calculations.

For example, in Databricks SQL:

```
SELECT
    *,
    ROW_NUMBER() OVER (
        PARTITION BY customer_id
        ORDER BY updated_at DESC
    ) AS rn
FROM customers
QUALIFY rn = 1;
```

This can replace the outer CTE or subquery in many cases.

For your data-engineering work, pay attention to SQL dialects rather than assuming every query runs unchanged everywhere.

## **11. Test your understanding**

Before considering yourself comfortable with window functions, try these questions without looking at the explanations.

**Window Functions Knowledge Check**

0/10 answered

**1. Which function preserves all original rows while calculating department totals?**

GROUP BY

SUM() OVER (PARTITION BY department)

DISTINCT

**2. You need unique row numbers even when salaries are equal. Which function?**

RANK()

DENSE_RANK()

ROW_NUMBER()

**3. Sales: 100, 90, 90, 80. What is DENSE_RANK for 80?**

3

4

5

**4. Which function retrieves the previous month's sales?**

LEAD()

LAG()

LAST_VALUE()

**5. What does NTILE(4) do?**

Finds four highest values

Creates four approximately equal-sized row groups

Calculates four averages

**6. Why can't you directly filter ROW_NUMBER() in WHERE?**

WHERE runs before window calculations

ROW_NUMBER only works with GROUP BY

WHERE only supports strings

**7. What does UNBOUNDED PRECEDING mean?**

Last row

Current row

First row in the window

**8. Which function calculates the next row's value?**

LAG()

LEAD()

FIRST_VALUE()

**9. You need the latest record per customer. Which is the usual pattern?**

ROW_NUMBER + PARTITION BY + descending date

RANK + GROUP BY

NTILE + AVG

**10. What does ROWS BETWEEN 2 PRECEDING AND CURRENT ROW mean?**

Current and next two rows

Previous two rows and current row

All rows in the table

Check my answers

## **12. How to remember this permanently**

Don't try to remember all 15 functions in one sitting.

Use this learning sequence:

1. Understand `OVER`, `PARTITION BY`, `ORDER BY`.
2. Practise SUM, AVG and COUNT.
3. Master the three ranking functions.
4. Practise frames and running totals.
5. Master LAG and LEAD.
6. Learn FIRST_VALUE and LAST_VALUE.
7. Solve real business problems without looking at notes.

For long-term retention, revisit the concepts after 1 day, 3 days, 7 days and 14 days. Try writing queries from memory rather than rereading them.

**Your main mental model:**

- OVER = Define the window.
- PARTITION BY = Divide into groups.
- ORDER BY = Arrange rows.
- Frame = Select rows for the calculation.
- Aggregate = Calculate.
- Ranking = Assign positions.
- Value functions = Access other rows.

