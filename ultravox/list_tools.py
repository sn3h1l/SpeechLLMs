import requests

url = "https://api.ultravox.ai/api/tools"

headers = {"X-API-Key": ""}

response = requests.get(url, headers=headers)

print(response.json())