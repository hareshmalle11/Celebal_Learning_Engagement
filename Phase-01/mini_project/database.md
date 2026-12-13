# **Olist E-Commerce Database – Complete Table Relationships**

The Olist database contains **9 tables**. These tables are connected mainly through customer IDs, order IDs, product IDs, seller IDs, and product category names.

## **1. Customers → Orders**

**Tables:** `customers` and `orders`

- `customers` stores customer information.
- `orders` stores the orders placed by customers.
- Both tables are connected through `customer_id`.
- `customer_id` is the Primary Key in `customers` and Foreign Key in `orders`.

**Relationship:** One-to-Many (1:N)

One customer record can be associated with an order in the `orders` table. In the Olist dataset, a customer may have multiple orders under the same `customer_unique_id`, even though each order can have a different `customer_id`.

## **2. Orders → Order Items**

**Tables:** `orders` and `order_items`

- `orders` stores general order information.
- `order_items` stores the individual products included in each order.
- Both tables are connected through `order_id`.
- `order_id` is the Primary Key in `orders` and Foreign Key in `order_items`.

**Relationship:** One-to-Many (1:N)

One order can contain multiple products. Each product entry is stored as a separate row in `order_items`.

## **3. Orders → Order Payments**

**Tables:** `orders` and `order_payments`

- `orders` stores order information.
- `order_payments` stores payment details such as payment type, installments, and payment value.
- Both tables are connected through `order_id`.

**Relationship:** One-to-Many (1:N)

One order can have multiple payment records. For example, an order may have more than one payment entry or payment method.

## **4. Orders → Order Reviews**

**Tables:** `orders` and `order_reviews`

- `orders` stores the order information.
- `order_reviews` stores customer ratings and feedback.
- Both tables are connected through `order_id`.

**Relationship:** One-to-Many (1:N) in the schema.

An order can have review records containing a score, comment, review creation date, and response timestamp.

## **5. Products → Order Items**

**Tables:** `products` and `order_items`

- `products` stores product details such as category, weight, dimensions, and photos.
- `order_items` stores products sold in individual orders.
- Both tables are connected through `product_id`.
- `product_id` is the Primary Key in `products` and Foreign Key in `order_items`.

**Relationship:** One-to-Many (1:N)

One product can appear in multiple order items because the same product can be purchased in different orders.

## **6. Sellers → Order Items**

**Tables:** `sellers` and `order_items`

- `sellers` stores seller information such as city, state, and ZIP-code prefix.
- `order_items` identifies which seller supplied each product in an order.
- Both tables are connected through `seller_id`.
- `seller_id` is the Primary Key in `sellers` and Foreign Key in `order_items`.

**Relationship:** One-to-Many (1:N)

One seller can sell multiple products across different orders.

## **7. Products → Product Category Translation**

**Tables:** `products` and `product_category_name_translation`

- `products` stores the original product category name, mostly in Portuguese.
- `product_category_name_translation` stores the English translation of those category names.
- Both tables are connected through `product_category_name`.

**Relationship:** Many-to-One (N:1) from products to category translation.

Multiple products can belong to the same category, and the translation table provides the English name for that category.

## **8. Geolocation Table**

**Table:** `geolocation`

- Stores geographical information such as ZIP-code prefix, latitude, longitude, city, and state.
- It is not directly connected to the other tables through a declared foreign key.
- `geolocation_zip_code_prefix` can be matched with the ZIP-code prefix in `customers` and `sellers`.

**Relationship:** Logical relationship through ZIP-code prefix, not an enforced foreign key.

One ZIP-code prefix can have multiple geographical records.

## **Overall Database Relationship Structure**

```
customers
    |
    | customer_id
    |
  orders
    |
    |----------------------|
    |                      |
    | order_id             | order_id
    |                      |
order_items           order_payments
    |
    |----------------------|
    |                      |
    | product_id           | seller_id
    |                      |
 products               sellers
    |
    | product_category_name
    |
product_category_name_translation


orders
    |
    | order_id
    |
order_reviews


customers
    |
    | customer_zip_code_prefix
    |
geolocation

sellers
    |
    | seller_zip_code_prefix
    |
geolocation
```

## **Important Things to Remember**

| Column                     | Purpose                                                         |
| -------------------------- | --------------------------------------------------------------- |
| `customer_id`              | Connects customers with orders                                  |
| `customer_unique_id`       | Identifies the actual customer across multiple customer records |
| `order_id`                 | Connects orders with items, payments, and reviews               |
| `product_id`               | Connects products with order items                              |
| `seller_id`                | Connects sellers with order items                               |
| `product_category_name`    | Connects products with category translations                    |
| `customer_zip_code_prefix` | Can match customer location with geolocation                    |
| `seller_zip_code_prefix`   | Can match seller location with geolocation                      |

