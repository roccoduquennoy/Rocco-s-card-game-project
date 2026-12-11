
import requests
import json

url = "https://cards.alteredcore.org/api/cards"

params = {
    "set.reference": "CORE",
    "faction.code": "AX",
    "page": 1
}

response = requests.get(url, params=params, timeout=30)
response.raise_for_status()

data = response.json()

print("\n--- TOP LEVEL KEYS ---")
print(data.keys())

cards = data.get("member", [])

print("\n--- NUMBER OF CARDS ---")
print(len(cards))

if cards:
    print("\n--- FIRST CARD STRUCTURE ---")
    print(json.dumps(cards[0], indent=4))
