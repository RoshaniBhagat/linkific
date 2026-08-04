import os
import requests
import pandas as pd

# ---------------- API Details ----------------
url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 12.97,
    "longitude": 77.59,
    "current_weather": True
}

# ---------------- Fetch Data ----------------
response = requests.get(url, params=params)
response.raise_for_status()  # Raises an error if the request fails

data = response.json()

# ---------------- Convert to DataFrame ----------------
df = pd.DataFrame([data["current_weather"]])

# ---------------- Create Output Folder ----------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "data", "raw", "api")

os.makedirs(OUTPUT_DIR, exist_ok=True)

# ---------------- Save CSV ----------------
output_file = os.path.join(OUTPUT_DIR, "weather.csv")
df.to_csv(output_file, index=False)

print("Weather data saved successfully!")
print(f"Location: {output_file}")
print(df.head())