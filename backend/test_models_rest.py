import os
import requests
import json
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("GEMINI_API_KEY").strip()

models = [
    "gemini-2.5-flash",
    "gemini-2.5-pro",
    "gemini-2.5-flash-lite",
    "gemini-3.6-flash",
    "gemini-3.7-flash",
    "gemini-flash-latest",
    "gemini-pro-latest"
]

print(f"Testing key {key[:12]}... across {len(models)} models\n")

for m in models:
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent"
    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": key
    }
    payload = {
        "contents": [{"parts": [{"text": "Say hello!"}]}]
    }
    try:
        r = requests.post(url, headers=headers, json=payload, timeout=5)
        print(f"Model [{m}]: Status {r.status_code}")
        if r.status_code == 200:
            res = r.json()
            text = res['candidates'][0]['content']['parts'][0]['text']
            print(f"  -> SUCCESS! Response: {text.strip()}")
        else:
            print(f"  -> Error: {r.text[:200]}")
    except Exception as e:
        print(f"Model [{m}]: Request exception: {e}")
