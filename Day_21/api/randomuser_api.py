import os
import requests
import pandas as pd

# ---------------- API URL ----------------
url = "https://randomuser.me/api/?results=20"

# ---------------- Fetch Data ----------------
response = requests.get(url)
response.raise_for_status()  # Check for HTTP errors

results = response.json()["results"]

# ---------------- Convert to DataFrame ----------------
df = pd.json_normalize(results)

# ---------------- Create Output Folder ----------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "data", "raw", "api")

os.makedirs(OUTPUT_DIR, exist_ok=True)

# ---------------- Save CSV ----------------
output_file = os.path.join(OUTPUT_DIR, "random_users.csv")
df.to_csv(output_file, index=False)

print("Random users data saved successfully!")
print(f"Location: {output_file}")
print(df.head())