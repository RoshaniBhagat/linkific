from faker import Faker
import pandas as pd
import random
import os

fake = Faker("en_IN")

# Create output folder
os.makedirs("Day_20/data/ecommerce", exist_ok=True)

# ---------------- Customers ----------------
customers = []

for i in range(1, 101):
    customers.append({
        "customer_id": i,
        "name": fake.name(),
        "email": fake.email(),
        "phone": fake.phone_number(),
        "city": fake.city(),
        "registration_date": fake.date_between(start_date="-2y", end_date="today")
    })

customers_df = pd.DataFrame(customers)

# ---------------- Products ----------------
products = []

product_names = [
    "Laptop", "Mouse", "Keyboard", "Monitor",
    "Headphones", "Printer", "USB Cable", "SSD"
]

for i in range(1, 21):
    products.append({
        "product_id": i,
        "product_name": random.choice(product_names),
        "price": random.randint(500, 50000),
        "stock": random.randint(10, 100)
    })

products_df = pd.DataFrame(products)

# ---------------- Orders ----------------
orders = []

for i in range(1, 501):
    customer = random.randint(1, 100)
    product = random.randint(1, 20)

    price = products_df.loc[
        products_df["product_id"] == product, "price"
    ].values[0]

    quantity = random.randint(1, 5)

    orders.append({
        "order_id": i,
        "customer_id": customer,
        "product_id": product,
        "quantity": quantity,
        "total_amount": price * quantity,
        "order_date": fake.date_between(start_date="-1y", end_date="today")
    })

orders_df = pd.DataFrame(orders)

# ---------------- Save Files ----------------
customers_df.to_csv("Day_20/data/ecommerce/customers.csv", index=False)
products_df.to_csv("Day_20/data/ecommerce/products.csv", index=False)
orders_df.to_csv("Day_20/data/ecommerce/orders.csv", index=False)

print("E-commerce dataset generated successfully!")