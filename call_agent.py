import requests
import os

VAPI_API_KEY = os.getenv("0cb96716-881c-4679-9558-b23e5256972d")  # MUST be PRIVATE KEY
ASSISTANT_ID = os.getenv("e7277ed5-3942-4eef-9aba-adcac3f24338")
PHONE_NUMBER_ID = os.getenv("cd6a6d77-ce63-40d5-a565-5b6ae7daf0db")

def make_call(name, phone, purpose):
    try:
        url = "https://api.vapi.ai/call"

        headers = {
            "Authorization": f"Bearer {VAPI_API_KEY}",
            "Content-Type": "application/json"
        }

        payload = {
            "assistantId": ASSISTANT_ID,
            "phoneNumberId": PHONE_NUMBER_ID,
            "customer": {
                "number": phone,
                "name": name
            },
            "metadata": {
                "purpose": purpose
            }
        }

        response = requests.post(url, json=payload, headers=headers)

        print("VAPI STATUS:", response.status_code)
        print("VAPI RESPONSE:", response.text)

        if response.status_code not in [200, 201]:
            return None

        return response.json().get("id")

    except Exception as e:
        print("CALL ERROR:", e)
        return None
