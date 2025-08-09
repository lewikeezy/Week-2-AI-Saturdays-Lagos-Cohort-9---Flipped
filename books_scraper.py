# books_scraper.py
import requests
from bs4 import BeautifulSoup

# Target website (safe for scraping)
url = "http://books.toscrape.com/"

# Send a GET request to the website
response = requests.get(url)
response.raise_for_status()  # Check for request errors

# Parse the HTML content
soup = BeautifulSoup(response.text, "html.parser")

# Find all book containers
books = soup.find_all("article", class_="product_pod")

# Loop through books and extract title + price
for book in books:
    title = book.h3.a["title"]
    price = book.find("p", class_="price_color").text
    print(f"{title} — {price}")
