import requests

url = "https://api.ultravox.ai/api/tools"
payload = {
    "name": "phone_number_validator",
    "definition": {
        "modelToolName": "validatePhoneNumber",
        "description": "Validates if a phone number is exactly 10 digits long and contains only numeric characters. Returns true if valid, false otherwise.",
        "dynamicParameters": [
            {
                "name": "phone_number",
                "location": "PARAMETER_LOCATION_BODY",
                "schema": {
                    "type": "string",
                    "description": "The phone number string to validate (should be 10 digits)"
                },
                "required": True
            }
        ],
        "staticParameters": [],
        "automaticParameters": [],
        "requirements": {
            "httpSecurityOptions": {
                "options": [
                    {
                        "requirements": {}
                    }
                ]
            },
            "requiredParameterOverrides": []
        },
        "timeout": "10s",
        "precomputable": True,
        "http": {
            "baseUrlPattern": "https://edf5a0d1e2a3.ngrok-free.app",
            "httpMethod": "POST"
        },
        "defaultReaction": "AGENT_REACTION_SPEAKS"
    }
}
headers = {
    "X-API-Key": "",
    "Content-Type": "application/json"
}

response = requests.post(url, json=payload, headers=headers)
print(response.json())