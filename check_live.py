import requests
from datetime import date

API_KEY = "1f702590-f1a4-446a-bd84-5bfdeb5e1c76"

headers = {
    "x-rapidapi-key": API_KEY,
    "x-rapidapi-host": "cricket.highlightly.net"
}

# Get live matches only
response = requests.get(
    "https://cricket.highlightly.net/matches",
    headers=headers,
    params={"date": str(date.today())}
)

data = response.json()
for match in data["data"]:
    print(match["homeTeam"]["name"], "vs", match["awayTeam"]["name"], "→", match["state"]["description"])