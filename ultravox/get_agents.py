

import requests

url = "https://api.ultravox.ai/api/agents/c21173cd-fcec-433d-af8f-05b51213074c"

headers = {"X-API-Key": ""}

response = requests.get(url, headers=headers)

print(response.json())

