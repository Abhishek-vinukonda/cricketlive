import requests

API_KEY = "1f702590-f1a4-446a-bd84-5bfdeb5e1c76"

# Correct base URL from documentation
url = "https://cricket.highlightly.net/matches"

headers = {
    "x-rapidapi-key": API_KEY,
    "x-rapidapi-host": "cricket.highlightly.net"
}

# Get today's matches
from datetime import date
params = {
    "date": str(date.today())
}

response = requests.get(url, headers=headers, params=params)
print("Status:", response.status_code)
print("Response:", response.text[:1000])