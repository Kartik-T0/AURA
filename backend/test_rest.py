import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("GEMINI_API_KEY").strip()

url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"
headers = {
    "Content-Type": "application/json",
    "x-goog-api-key": key
}
payload = {
    "contents": [{
        "parts": [{"text": "Hello, say test"}]
    }]
}

r = requests.post(url, headers=headers, json=payload)
print(f"Status Code: {r.status_code}")
print(f"Headers: {r.headers}")
try:
    print(f"Full JSON: {json.dumps(r.json(), indent=2)}")
except Exception:
    print(f"Raw Text: {r.text}")
