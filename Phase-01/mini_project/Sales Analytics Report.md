# **Olist E-Commerce Sales Analytics Report**

**Database:** PostgreSQL\
**Dataset:** Olist Brazilian E-Commerce Dataset

## **1. Top 5 Customers by Spending**

**Question:** Who are the top 5 customers based on their total spending?

**SQL Query:**

```
SELECT
    c.customer_unique_id,
    ROUND(SUM(oi.price), 2) AS total_spending
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
GROUP BY c.customer_unique_id
ORDER BY total_spending DESC
LIMIT 5;
```

**Output:**

| Customer ID                      | Total Spending |
| -------------------------------- | -------------- |
| 0a0a92112bd4c708ca5fde585afaa872 | 13,440.00      |
| da122df9eeddfedc1dc1f5349a1a690c | 7,388.00       |
| 763c8b1c9c68a0229c42c9fc6f662b93 | 7,160.00       |
| dc4802a71eae9be1dd28f5d788ceb526 | 6,735.00       |
| 459bef486812aa25204be022145caa62 | 6,729.00       |

**Insight:** The highest-spending customer contributed 13,440 in product purchases, significantly more than the other top customers.

## **2. Revenue by Year**

**Question:** How much revenue was generated in each year?

**SQL Query:**

```
SELECT
    EXTRACT(YEAR FROM o.order_purchase_timestamp) AS year,
    ROUND(SUM(oi.price), 2) AS yearly_revenue
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
GROUP BY year
ORDER BY year
LIMIT 5;
```

**Output:**

| Year | Revenue      |
| ---- | ------------ |
| 2016 | 49,785.92    |
| 2017 | 6,155,806.98 |
| 2018 | 7,386,050.80 |

**Insight:** Revenue increased significantly from 2017 to 2018. However, 2018 contains only partial-year data, so this is not a full-year comparison.

## **3. Top 5 Products by Revenue**

**Question:** Which 5 products generated the highest revenue?

**SQL Query:**

```
SELECT
    product_id,
    ROUND(SUM(price), 2) AS total_revenue
FROM order_items
GROUP BY product_id
ORDER BY total_revenue DESC
LIMIT 5;
```

**Output:**

| Product ID                       | Revenue   |
| -------------------------------- | --------- |
| bb50f2e236e5eea0100680137654686c | 63,885.00 |
| 6cdd53843498f92890544667809f1595 | 54,730.20 |
| d6160fb7873f184099d9bc95e30376af | 48,899.34 |
| d1c427060a0f73f6b889a5c7c61f2ac4 | 47,214.51 |
| 99a4788cb24856965c36a24e339b6058 | 43,025.56 |

**Insight:** The first product generated the highest revenue of 63,885 among all products.

## **4. Top 5 Sellers by Revenue**

**Question:** Which sellers generated the highest revenue?

**SQL Query:**

```
SELECT
    seller_id,
    ROUND(SUM(price), 2) AS total_revenue
FROM order_items
GROUP BY seller_id
ORDER BY total_revenue DESC
LIMIT 5;
```

**Output:**

| Seller ID                        | Revenue    |
| -------------------------------- | ---------- |
| 4869f7a5dfa277a7dca6462dcf3b52b2 | 229,472.63 |
| 53243585a1d6dc2643021fd1853d8905 | 222,776.05 |
| 4a3ca9315b744ce9f8e9374361493884 | 200,472.92 |
| fa1c13f2614d7b5c4749cbc52fecda94 | 194,042.03 |
| 7c67e1448b00f6e969d365cea6b010ab | 187,923.89 |

**Insight:** The top seller generated 229,472.63 in revenue, making it the highest-performing seller in the dataset.

## **5. Top 5 Order Statuses**

**Question:** What are the most common order statuses?

**SQL Query:**

```
SELECT
    order_status,
    COUNT(*) AS total_orders
FROM orders
GROUP BY order_status
ORDER BY total_orders DESC
LIMIT 5;
```

**Output:**

| Order Status | Total Orders |
| ------------ | ------------ |
| delivered    | 96,478       |
| shipped      | 1,107        |
| canceled     | 625          |
| unavailable  | 609          |
| invoiced     | 314          |

**Insight:** Most orders have been successfully delivered. Delivered orders account for approximately 97% of all orders.

## **6. Top 5 Product Categories by Revenue**

**Question:** Which product categories generated the highest revenue?

**SQL Query:**

```
SELECT
    COALESCE(p.product_category_name, 'Unknown') AS category,
    ROUND(SUM(oi.price), 2) AS total_revenue
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
GROUP BY p.product_category_name
ORDER BY total_revenue DESC
LIMIT 5;
```

**Output:**

| Category               | Revenue      |
| ---------------------- | ------------ |
| beleza_saude           | 1,258,681.34 |
| relogios_presentes     | 1,205,005.68 |
| cama_mesa_banho        | 1,036,988.68 |
| esporte_lazer          | 988,048.97   |
| informatica_acessorios | 911,954.32   |

**Insight:** Beauty and health generated the highest revenue, followed by watches and gifts. These categories are important contributors to overall sales.

## **7. Average Order Value**

**Question:** What is the average amount spent per order?

**SQL Query:**

```
SELECT
    ROUND(AVG(order_total), 2) AS average_order_value
FROM (
    SELECT
        order_id,
        SUM(price) AS order_total
    FROM order_items
    GROUP BY order_id
) AS order_values;
```

**Output:**

| Average Order Value |
| ------------------- |
| 137.75              |

**Insight:** On average, customers spend 137.75 on products per order. This helps understand the typical order value of the business.

## **8. Payment Type Summary**

**Question:** Which payment methods are most commonly used by customers?

**SQL Query:**

```
SELECT
    payment_type,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(payment_value), 2) AS total_payment
FROM order_payments
GROUP BY payment_type
ORDER BY total_payment DESC
LIMIT 5;
```

**Output:**

| Payment Type | Total Orders | Total Payment |
| ------------ | ------------ | ------------- |
| credit_card  | 76,505       | 12,542,084.19 |
| boleto       | 19,784       | 2,869,361.27  |
| voucher      | 3,866        | 379,436.87    |
| debit_card   | 1,528        | 217,989.79    |
| not_defined  | 3            | 0.00          |

**Insight:** Credit cards are the most popular payment method, contributing the highest payment value of 12.54 million.

## **9. Top 5 States by Number of Customers**

**Question:** Which states have the highest number of customers?

**SQL Query:**

```
SELECT
    customer_state,
    COUNT(DISTINCT customer_unique_id) AS total_customers
FROM customers
GROUP BY customer_state
ORDER BY total_customers DESC
LIMIT 5;
```

**Output:**

| State | Total Customers |
| ----- | --------------- |
| SP    | 40,302          |
| RJ    | 12,384          |
| MG    | 11,259          |
| RS    | 5,277           |
| PR    | 4,882           |

**Insight:** São Paulo (SP) has the highest customer base, followed by Rio de Janeiro (RJ) and Minas Gerais (MG). Most customers among these top five states are from SP.

## **10. Customer Purchase Frequency**

**Question:** How frequently do customers place orders?

**SQL Query:**

```
SELECT
    CASE
        WHEN total_orders = 1 THEN '1 Order'
        WHEN total_orders = 2 THEN '2 Orders'
        ELSE '3 or More Orders'
    END AS purchase_group,
    COUNT(*) AS total_customers
FROM (
    SELECT
        c.customer_unique_id,
        COUNT(o.order_id) AS total_orders
    FROM customers c
    JOIN orders o ON c.customer_id = o.customer_id
    GROUP BY c.customer_unique_id
) AS customer_orders
GROUP BY purchase_group
ORDER BY total_customers DESC
LIMIT 5;
```

**Output:**

| Purchase Group   | Total Customers |
| ---------------- | --------------- |
| 1 Order          | 93,099          |
| 2 Orders         | 2,745           |
| 3 or More Orders | 252             |

**Insight:** Most customers placed only one order. Only a small number of customers made repeat purchases, indicating an opportunity to improve customer retention.

## **Conclusion**

This analysis provides an overview of Olist's sales performance, customers, products, sellers, payment methods, and order patterns.

The key findings are:

- Credit cards are the dominant payment method.
- Beauty and health is the highest-revenue product category.
- São Paulo has the largest customer base.
- Most orders are successfully delivered.
- Most customers purchase only once, showing an opportunity to improve repeat purchases.