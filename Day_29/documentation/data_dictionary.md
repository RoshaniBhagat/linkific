# Data Dictionary

## 1. dim_customer

Stores customer-related information.

| Column | Description | Data Type |
|---|---|---|
| customer_key | Unique warehouse key for customer | Integer |
| customer_id | Source customer identifier | Integer/String |
| customer_name | Customer name | Text |
| city | Customer city | Text |
| country | Customer country | Text |

---

## 2. dim_product

Stores product information.

| Column | Description | Data Type |
|---|---|---|
| product_key | Unique warehouse key | Integer |
| product_id | Source product identifier | Integer/String |
| product_name | Product name | Text |
| category | Product category | Text |
| price | Product price | Numeric |

---

## 3. dim_date

Stores calendar information.

| Column | Description | Data Type |
|---|---|---|
| date_key | Unique date key | Integer |
| full_date | Calendar date | Date |
| year | Year | Integer |
| month | Month number | Integer |
| month_name | Month name | Text |
| quarter | Quarter | Integer |

---

## 4. fact_sales

Stores sales transaction information.

| Column | Description | Data Type |
|---|---|---|
| sales_key | Unique sales record | Integer |
| customer_key | Customer foreign key | Integer |
| product_key | Product foreign key | Integer |
| date_key | Date foreign key | Integer |
| quantity | Quantity sold | Integer |
| sales_amount | Total sales amount | Numeric |

---

## 5. Relationships

fact_sales.customer_key
→ dim_customer.customer_key

fact_sales.product_key
→ dim_product.product_key

fact_sales.date_key
→ dim_date.date_key