# SQL Queries Implemented with Pandas

This activity uses the Olist CSV dataset to reproduce five simple SQL queries with Pandas.

## 1. First Five Orders

**SQL:**

```sql
SELECT order_id, customer_id, order_status
FROM orders
LIMIT 5;
```

**Pandas:**

```python
orders[["order_id", "customer_id", "order_status"]].head(5)
```

## 2. Delivered Orders

**SQL:**

```sql
SELECT order_id, order_status
FROM orders
WHERE order_status = 'delivered'
LIMIT 10;
```

**Pandas:**

```python
orders.loc[
    orders["order_status"] == "delivered",
    ["order_id", "order_status"]
].head(10)
```

## 3. Count Orders by Status

**SQL:**

```sql
SELECT order_status, COUNT(*) AS total_orders
FROM orders
GROUP BY order_status
ORDER BY total_orders DESC;
```

**Pandas:**

```python
orders.groupby("order_status")
      .size()
      .reset_index(name="total_orders")
      .sort_values("total_orders", ascending=False)
```

## 4. Top Five States by Customer Count

**SQL:**

```sql
SELECT customer_state, COUNT(*) AS total_customers
FROM customers
GROUP BY customer_state
ORDER BY total_customers DESC
LIMIT 5;
```

**Pandas:**

```python
customers.groupby("customer_state")
         .size()
         .reset_index(name="total_customers")
         .sort_values("total_customers", ascending=False)
         .head(5)
```

## 5. Top Five Payment Types by Total Payment Value

**SQL:**

```sql
SELECT payment_type, SUM(payment_value) AS total_payment
FROM payments
GROUP BY payment_type
ORDER BY total_payment DESC
LIMIT 5;
```

**Pandas:**

```python
payments.groupby("payment_type")["payment_value"]
        .sum()
        .reset_index(name="total_payment")
        .sort_values("total_payment", ascending=False)
        .head(5)
```

## Results

### 1. First Five Orders

| order_id | customer_id | order_status |
|---|---|---|
| e481f51cbdc54678b7cc49136f2d6af7 | 9ef432eb6251297304e76186b10a928d | delivered |
| 53cdb2fc8bc7dce0b6741e2150273451 | b0830fb4747a6c6d20dea0b8c802d7ef | delivered |
| 47770eb9100c2d0c44946d9cf07ec65d | 41ce2a54c0b03bf3443c3d931a367089 | delivered |
| 949d5b44dbf5de918fe9c16f97b45f8a | f88197465ea7920adcdbec7375364d82 | delivered |
| ad21c59c0840e6cb83a9ceb5573f8159 | 8ab97904e6daea8866dbdbc4fb7aad2c | delivered |

### 2. Delivered Orders

The result contains delivered orders. The first five results are shown above; the filtered query returned 96,478 delivered orders.

### 3. Order Count by Status

| order_status | total_orders |
|---|---:|
| delivered | 96478 |
| shipped | 1107 |
| canceled | 625 |
| unavailable | 609 |
| invoiced | 314 |
| processing | 301 |
| created | 5 |
| approved | 2 |

### 4. Top Five States by Customer Count

| customer_state | total_customers |
|---|---:|
| SP | 41746 |
| RJ | 12852 |
| MG | 11635 |
| RS | 5466 |
| PR | 5045 |

### 5. Top Five Payment Types by Total Payment Value

| payment_type | total_payment |
|---|---:|
| credit_card | 12542084.19 |
| boleto | 2869361.27 |
| voucher | 379436.87 |
| debit_card | 217989.79 |
| not_defined | 0.00 |
