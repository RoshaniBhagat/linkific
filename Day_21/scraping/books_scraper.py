import requests
import pandas as pd
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"

response = requests.get(url)

soup = BeautifulSoup(response.text, "lxml")

books = []

for article in soup.find_all("article", class_="product_pod"):

    title = article.h3.a["title"]

    price = article.find("p", class_="price_color").text

    books.append({
        "Title": title,
        "Price": price
    })

df = pd.DataFrame(books)

print(df.head())

df.to_csv(
    "Day_21/data/raw/scraping/books.csv",
    index=False
)