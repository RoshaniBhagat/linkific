import pandas as pd
import re

df = pd.read_csv("Day_18/data/customer_data.csv")

def clean_phone(phone):
    digits = re.sub(r"\D", "", str(phone))

    if digits.startswith("91"):
        digits = digits[2:]

    return digits

df["Phone"] = df["Phone"].apply(clean_phone)

email_pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'

df["Valid_Email"] = df["Email"].apply(
    lambda x: bool(re.match(email_pattern, str(x)))
)

df["Name"] = df["Name"].str.replace(r'[^A-Za-z ]', '', regex=True)

print(df)

df.to_csv("Day_18/data/clean_customer_data.csv", index=False)