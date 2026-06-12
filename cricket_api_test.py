import requests

API_KEY = "fcd5f6b5-c22d-45cd-9883-094fb27557c0"

URL = f"https://api.cricapi.com/v1/currentMatches?apikey={API_KEY}&offset=0"

response = requests.get(URL)

print("Status code:", response.status_code)
print("Raw response:", response.text)