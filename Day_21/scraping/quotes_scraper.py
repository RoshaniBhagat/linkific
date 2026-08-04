import requests
import pandas as pd
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com/"

response = requests.get(url)

soup = BeautifulSoup(response.text, "lxml")

quotes = []

for item in soup.find_all("div", class_="quote"):

    quote = item.find("span", class_="text").text

    author = item.find("small", class_="author").text

    quotes.append({
        "Quote": quote,
        "Author": author
    })

df = pd.DataFrame(quotes)

print(df.head())

df.to_csv(
    "Day_21/data/raw/scraping/quotes.csv",
    index=False
)