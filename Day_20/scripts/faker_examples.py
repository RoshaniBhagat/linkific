"""
This script demonstrates different features of the Faker library.
Run this file before generating large datasets.

Install:
    pip install faker
"""

from faker import Faker
import random

# ----------------------------------------------------
# Create Faker Object
# ----------------------------------------------------

fake = Faker()

print("=" * 60)
print("FAKER LIBRARY EXAMPLES")
print("=" * 60)

# ----------------------------------------------------
# Basic Personal Information
# ----------------------------------------------------

print("\nPERSON DETAILS")
print("-" * 40)

print("Name:", fake.name())
print("First Name:", fake.first_name())
print("Last Name:", fake.last_name())
print("Gender:", random.choice(["Male", "Female"]))
print("Age:", random.randint(18, 60))

# ----------------------------------------------------
# Address Providers
# ----------------------------------------------------

print("\nADDRESS DETAILS")
print("-" * 40)

print("Street:", fake.street_address())
print("City:", fake.city())
print("State:", fake.state())
print("Country:", fake.country())
print("Postal Code:", fake.postcode())
print("Full Address:")
print(fake.address())

# ----------------------------------------------------
# Contact Information
# ----------------------------------------------------

print("\nCONTACT DETAILS")
print("-" * 40)

print("Phone:", fake.phone_number())
print("Email:", fake.email())
print("Company Email:", fake.company_email())
print("Free Email:", fake.free_email())

# ----------------------------------------------------
# Company Information
# ----------------------------------------------------

print("\nCOMPANY DETAILS")
print("-" * 40)

print("Company:", fake.company())
print("Job:", fake.job())
print("Catch Phrase:", fake.catch_phrase())

# ----------------------------------------------------
# Internet Providers
# ----------------------------------------------------

print("\nINTERNET DETAILS")
print("-" * 40)

print("Username:", fake.user_name())
print("Password:", fake.password(length=12))
print("Domain:", fake.domain_name())
print("Website:", fake.url())
print("IPv4:", fake.ipv4())
print("IPv6:", fake.ipv6())

# ----------------------------------------------------
# Date & Time
# ----------------------------------------------------

print("\nDATE & TIME")
print("-" * 40)

print("Date:", fake.date())
print("Time:", fake.time())
print("Date Time:", fake.date_time())
print("This Year:", fake.date_this_year())
print("Last Year:", fake.date_this_decade())

# ----------------------------------------------------
# Banking
# ----------------------------------------------------

print("\nBANK DETAILS")
print("-" * 40)

print("Bank Country:", fake.bank_country())
print("IBAN:", fake.iban())
print("Currency:", fake.currency())

# ----------------------------------------------------
# Credit Card
# ----------------------------------------------------

print("\nCREDIT CARD")
print("-" * 40)

print("Card Number:", fake.credit_card_number())
print("Provider:", fake.credit_card_provider())
print("Expiry:", fake.credit_card_expire())

# ----------------------------------------------------
# Vehicle
# ----------------------------------------------------

print("\nVEHICLE")
print("-" * 40)

print("Vehicle Make:", fake.company())
print("Vehicle Number:", fake.license_plate())

# ----------------------------------------------------
# Product Style Data
# ----------------------------------------------------

print("\nPRODUCT SAMPLE")
print("-" * 40)

products = [
    "Laptop",
    "Keyboard",
    "Mouse",
    "Monitor",
    "Headphones",
    "USB Cable",
    "Hard Disk",
    "Printer"
]

categories = [
    "Electronics",
    "Accessories",
    "Computer",
    "Office"
]

print("Product:", random.choice(products))
print("Category:", random.choice(categories))
print("Price:", random.randint(500, 50000))

# ----------------------------------------------------
# Localization
# ----------------------------------------------------

print("\nLOCALIZATION")
print("-" * 40)

india = Faker("en_IN")

print("Indian Name:", india.name())
print("Indian Phone:", india.phone_number())
print("Indian Address:")
print(india.address())

# ----------------------------------------------------
# Generate Multiple Customers
# ----------------------------------------------------

print("\nSAMPLE CUSTOMER RECORDS")
print("-" * 40)

for i in range(1, 6):
    print({
        "customer_id": i,
        "name": fake.name(),
        "email": fake.email(),
        "city": fake.city(),
        "registration_date": fake.date_between(
            start_date="-2y",
            end_date="today"
        )
    })

# ----------------------------------------------------
# Generate Multiple Companies
# ----------------------------------------------------

print("\nCOMPANY RECORDS")
print("-" * 40)

for i in range(5):
    print({
        "company": fake.company(),
        "job": fake.job(),
        "website": fake.url()
    })

# ----------------------------------------------------
# Random Numbers
# ----------------------------------------------------

print("\nNUMBERS")
print("-" * 40)

print("Integer:", random.randint(1, 100))
print("Float:", round(random.uniform(10, 500), 2))
print("Boolean:", random.choice([True, False]))

# ----------------------------------------------------
# Lorem Ipsum
# ----------------------------------------------------

print("\nTEXT")
print("-" * 40)

print(fake.sentence())
print(fake.paragraph())

print("\nDone!")