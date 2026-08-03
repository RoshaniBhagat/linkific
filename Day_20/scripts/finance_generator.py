from faker import Faker
import pandas as pd
import random
import os

fake = Faker("en_IN")

# Create output folder
os.makedirs("Day_20/data/finance", exist_ok=True)

# ---------------- Accounts ----------------
accounts = []

account_types = ["Savings", "Current"]

for i in range(1, 101):
    accounts.append({
        "account_id": i,
        "customer_name": fake.name(),
        "account_type": random.choice(account_types),
        "balance": round(random.uniform(5000, 500000), 2),
        "opened_date": fake.date_between(start_date="-5y", end_date="today")
    })

accounts_df = pd.DataFrame(accounts)

# ---------------- Transactions ----------------
transactions = []

transaction_types = ["Credit", "Debit"]

for i in range(1, 501):
    account_id = random.randint(1, 100)

    transactions.append({
        "transaction_id": i,
        "account_id": account_id,
        "transaction_type": random.choice(transaction_types),
        "amount": round(random.uniform(100, 50000), 2),
        "transaction_date": fake.date_between(start_date="-1y", end_date="today")
    })

transactions_df = pd.DataFrame(transactions)

# ---------------- Loans ----------------
loans = []

loan_types = ["Home Loan", "Car Loan", "Education Loan", "Personal Loan"]
loan_status = ["Approved", "Pending", "Rejected"]

for i in range(1, 101):
    loans.append({
        "loan_id": i,
        "account_id": random.randint(1, 100),
        "loan_type": random.choice(loan_types),
        "loan_amount": random.randint(50000, 1000000),
        "interest_rate": round(random.uniform(7.5, 12.5), 2),
        "status": random.choice(loan_status)
    })

loans_df = pd.DataFrame(loans)

# ---------------- Save CSV ----------------
accounts_df.to_csv("Day_20/data/finance/accounts.csv", index=False)
transactions_df.to_csv("Day_20/data/finance/transactions.csv", index=False)
loans_df.to_csv("Day_20/data/finance/loans.csv", index=False)

print("Finance dataset generated successfully!")