import json
import requests
from bs4 import BeautifulSoup

raw_data = {}

url = input("Enter the url of website for scraping: ")

try:
    response = requests.get(url)

    if response.status_code == 200:

        soup = BeautifulSoup(response.content, "html.parser")

        title = soup.title.text
        raw_data["title"] = title.strip()

        price = soup.find(class_="price")
        prices = soup.find(class_="prices")
        data = soup.find(class_="data")

        if price:
            raw_data["price"] = price.text.strip()

        elif prices:
            raw_data["price"] = prices.text.strip()

        else:
            raw_data["price"] = ""

        if data:
            raw_data["data"] = data.text.strip()

        else:
            raw_data["data"] = ""

    else:
        raw_data["status"] = "Website blocked scraping"

except:
    raw_data["status"] = "Invalid URL or network error"

with open("data.json", "w") as file:
    json.dump(raw_data, file, indent=4)

print("Data stored successfully!")