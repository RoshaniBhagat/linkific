import os
import requests
import pandas as pd

# ---------------- API URL ----------------
url = "https://jsonplaceholder.typicode.com/users"

# ---------------- Fetch Data ----------------
response = requests.get(url)
response.raise_for_status()  # Check for HTTP errors

users = response.json()

# ---------------- Convert to DataFrame ----------------
df = pd.json_normalize(users)

# ---------------- Create Output Folder ----------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "data", "raw", "api")

os.makedirs(OUTPUT_DIR, exist_ok=True)

# ---------------- Save CSV ----------------
output_file = os.path.join(OUTPUT_DIR, "users.csv")
df.to_csv(output_file, index=False)

print("Users data saved successfully!")
print(f"Location: {output_file}")
print(df.head())