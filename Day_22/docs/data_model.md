                dim_products
+--------------------------------+
| product_id (PK)                |
| product_name                   |
| category                       |
| price                          |
+--------------------------------+


              dim_customers
+--------------------------------+
| customer_id (PK)               |
| customer_name                  |
+--------------------------------+


                  fact_sales
+--------------------------------+
| sale_id (PK)                   |
| customer_id (FK)               |
| total                          |
| discounted_total               |
| total_products                 |
| total_quantity                 |
+--------------------------------+

Relationship:

dim_customers
       |
       |
       |
fact_sales

dim_products
(Current project uses product data independently for analytics.)