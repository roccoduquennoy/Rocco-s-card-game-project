import requests

url = "https://cards.alteredcore.org/api/cards"

params = {
    "set.reference": "CORE",
    "faction.code": "AX",
    "page": 1
}

response = requests.get(url, params=params, timeout=30)

print("Status:", response.status_code)
print(response.json())