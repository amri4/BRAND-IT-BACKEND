
import re
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://mahmoudelfar.com"

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}


def get_product(barcode: str):
    if not barcode.isdigit():
        raise ValueError("Invalid barcode")

    url = f"{BASE_URL}/products/{barcode}"

    response = requests.get(
        url,
        headers=HEADERS,
        timeout=15
    )

    if response.status_code == 404:
        return None

    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    title = soup.find("h1")
    price = soup.select_one(
        '[itemprop="price"], .price-item--regular'
    )

    if not title or not price:
        return None

    return {
        "market": "Mahmoud ElFar",
        "barcode": barcode,
        "name": title.get_text(strip=True),
        "price": price.get("content") or price.get_text(strip=True),
        "url": response.url
    }
