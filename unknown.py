# webscrapping
import requests
from bs4 import BeautifulSoup

# This is the Amazon product link we want to track
URL = "https://a.co/d/5Ck9br7"

# Amazon blocks bots, so we must send headers to pretend we are a normal browser
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept-Language": "en-US,en;q=0.9"
}

# Send a GET request to Amazon to download the page HTML
response = requests.get(URL, headers=headers)

# Parse the HTML content using BeautifulSoup and lxml parser
soup = BeautifulSoup(response.content, "lxml")

# Try to find the product title by searching for HTML tag: <span id="productTitle">
title_tag = soup.find("span", id="productTitle")
if title_tag:
    title = title_tag.get_text().strip()
else:
    title = "Product title not found"

# Try to find the price in HTML tag: <span class="a-price-whole">
price_tag = soup.find("span", class_="a-price-whole")
if price_tag:
    price = price_tag.get_text().strip()
else:
    price = "Price not found"

# Print extracted information
print("Product:", title)
print("Price:", price)
