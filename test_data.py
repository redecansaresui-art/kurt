import requests


url = "http://127.0.0.1:5000/api/sensor-data"

response = requests.post(url)

print(response.json())