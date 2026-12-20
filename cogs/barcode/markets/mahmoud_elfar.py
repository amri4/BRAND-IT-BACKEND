import requests

url = "https://mahmoudelfar.com"

response = requests.get(url, timeout=15)

def get_product(barcode):
    return {
        "error": "Mahmoud ElFar integration unavailable",
        "barcode": barcode
    }

print("Status:", response.status_code)
print("Final URL:", response.url)
print(response.text[:3000])