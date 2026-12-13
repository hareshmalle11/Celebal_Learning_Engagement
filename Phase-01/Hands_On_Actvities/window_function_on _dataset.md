# **10 SQL Window Function Practice Questions with Queries**

### **1. Find the 3rd highest order value for each customer.**

```
WITH order_values AS (
    SELECT
        o.customer_id,
        o.order_id,
        SUM(oi.price) AS order_value
    FROM orders o
    JOIN order_items oi ON o.order_id = oi.order_id
    GROUP BY o.customer_id, o.order_id
),
ranked_orders AS (
    SELECT *,
        DENSE_RANK() OVER (
            PARTITION BY customer_id
            ORDER BY order_value DESC
        ) AS rnk
    FROM order_values
)
SELECT *
FROM ranked_orders
WHERE rnk = 3;
```

### **2. Find the top 3 products based on total sales.**

```
WITH product_sales AS (
    SELECT
        product_id,
        SUM(price) AS total_sales
    FROM order_items
    GROUP BY product_id
),
ranked_products AS (
    SELECT *,
        DENSE_RANK() OVER (
            ORDER BY total_sales DESC
        ) AS rnk
    FROM product_sales
)
SELECT *
FROM ranked_products
WHERE rnk <= 3;
```

### **3. Display each customer's orders with a sequential order number.**

```
SELECT
    customer_id,
    order_id,
    order_purchase_timestamp,
    ROW_NUMBER() OVER (
        PARTITION BY customer_id
        ORDER BY order_purchase_timestamp
    ) AS order_number
FROM orders;
```

### **4. Calculate month-over-month sales growth.**

```
WITH monthly_sales AS (
    SELECT
        DATE_TRUNC('month', o.order_purchase_timestamp) AS month,
        SUM(oi.price) AS revenue
    FROM orders o
    JOIN order_items oi ON o.order_id = oi.order_id
    GROUP BY 1
),
comparison AS (
    SELECT
        month,
        revenue,
        LAG(revenue) OVER (ORDER BY month) AS previous_revenue
    FROM monthly_sales
)
SELECT
    month,
    revenue,
    previous_revenue,
    ROUND(
        ((revenue - previous_revenue) /
        NULLIF(previous_revenue, 0)) * 100, 2
    ) AS growth_percentage
FROM comparison
ORDER BY month;
```

### **5. Find the next purchase date for each customer.**

```
SELECT
    customer_id,
    order_id,
    order_purchase_timestamp,
    LEAD(order_purchase_timestamp) OVER (
        PARTITION BY customer_id
        ORDER BY order_purchase_timestamp
    ) AS next_order_date
FROM orders;
```

### **6. Calculate the running total of sales for each order.**

```
SELECT
    order_id,
    order_item_id,
    price,
    SUM(price) OVER (
        PARTITION BY order_id
        ORDER BY order_item_id
    ) AS running_total
FROM order_items;
```

### **7. Find products whose price is higher than the average product price.**

```
SELECT *
FROM (
    SELECT
        product_id,
        price,
        AVG(price) OVER () AS average_price
    FROM order_items
) AS product_prices
WHERE price > average_price;
```

### **8. Find the first purchase date for each customer.**

```
SELECT
    customer_id,
    order_id,
    order_purchase_timestamp,
    FIRST_VALUE(order_purchase_timestamp) OVER (
        PARTITION BY customer_id
        ORDER BY order_purchase_timestamp
    ) AS first_order_date
FROM orders;
```

### **9. Find the latest purchase date for each customer.**

```
SELECT
    customer_id,
    order_id,
    order_purchase_timestamp,
    LAST_VALUE(order_purchase_timestamp) OVER (
        PARTITION BY customer_id
        ORDER BY order_purchase_timestamp
        ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING
    ) AS latest_order_date
FROM orders;
```

### **10. Divide customers into 4 groups based on their total spending.**

```
WITH customer_spending AS (
    SELECT
        o.customer_id,
        SUM(oi.price) AS total_spending
    FROM orders o
    JOIN order_items oi ON o.order_id = oi.order_id
    GROUP BY o.customer_id
)
SELECT
    customer_id,
    total_spending,
    NTILE(4) OVER (
        ORDER BY total_spending DESC
    ) AS spending_group
FROM customer_spending;
```

