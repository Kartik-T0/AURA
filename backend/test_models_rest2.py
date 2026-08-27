import os
import requests
import json
import time
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("GEMINI_API_KEY").strip()

models = [
    "gemini-3.5-flash-lite",
    "gemini-3.6-flash",
    "gemini-3.7-flash",
    "gemini-3.1-pro-preview"
]

print(f"Testing key {key[:12]}...\n")

for m in models:
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent"
    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": key
    }
    payload = {
        "contents": [{"parts": [{"text": "Hello, say 'System online!' in 3 words."}]}]
    }
    t0 = time.time()
    try:
        r = requests.post(url, headers=headers, json=payload, timeout=25)
        dt = time.time() - t0
        print(f"Model [{m}]: Status {r.status_code} in {dt:.2f}s")
        if r.status_code == 200:
            res = r.json()
            text = res['candidates'][0]['content']['parts'][0]['text']
            print(f"  -> SUCCESS! Output: {text.strip()}")
        else:
            print(f"  -> Error: {r.text[:300]}")
    except Exception as e:
        print(f"Model [{m}]: Exception: {e}")
