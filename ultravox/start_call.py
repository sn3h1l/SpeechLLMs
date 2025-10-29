import requests

url = "https://api.ultravox.ai/api/agents/{agent_id}/calls"

payload = {
    "templateContext": {},
    "initialMessages": [
        {
            "role": "MESSAGE_ROLE_AGENT",
            "text": "Hello! How can I assist you today?",
            #"invocationId": "test1",
            #"toolName": "<string>",
            "errorDetails": "Error message",
            "medium": "MESSAGE_MEDIUM_VOICE",
            # "callStageMessageIndex": 123,
            # "callStageId": "<string>",
            # "callState": {},
            # "timespan": {
            #     "start": "<string>",
            #     "end": "<string>"
            # }
        }
    ],
    "maxDuration": "120s",
    "recordingEnabled": True,
    "initialOutputMedium": "MESSAGE_MEDIUM_VOICE",
}
headers = {
    "X-API-Key": "",
    "Content-Type": "application/json"
}

response = requests.post(url, json=payload, headers=headers)

print(response.json().keys())
print(response.json()["joinUrl"])
