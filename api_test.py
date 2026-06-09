import requests 
response = requests.get("https://api.github.com")
print ("Status Code:", response.status_code)
data = response.json()
print(type(data))
print(list(data.keys())[:5])