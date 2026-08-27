import requests
import os
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("GEMINI_API_KEY")

print(f"Testing Key: {key}")

# Test 1: Query parameter 'key' on Generative Language API
print("\n--- Test 1: GenerativeLanguage with ?key= ---")
try:
    r = requests.get(f"https://generativelanguage.googleapis.com/v1beta/models?key={key}")
    print(f"Status: {r.status_code}")
    print(f"Body: {r.text[:300]}")
except Exception as e:
    print(f"Error: {e}")

# Test 2: Header 'x-goog-api-key' on Generative Language API
print("\n--- Test 2: GenerativeLanguage with x-goog-api-key ---")
try:
    r = requests.get("https://generativelanguage.googleapis.com/v1beta/models", headers={"x-goog-api-key": key})
    print(f"Status: {r.status_code}")
    print(f"Body: {r.text[:300]}")
except Exception as e:
    print(f"Error: {e}")

# Test 3: Header 'Authorization: Bearer' on Generative Language API
print("\n--- Test 3: GenerativeLanguage with Bearer Token ---")
try:
    r = requests.get("https://generativelanguage.googleapis.com/v1beta/models", headers={"Authorization": f"Bearer {key}"})
    print(f"Status: {r.status_code}")
    print(f"Body: {r.text[:300]}")
except Exception as e:
    print(f"Error: {e}")

# Test 4: Generative Language generateContent POST with ?key=
print("\n--- Test 4: generateContent with ?key= ---")
try:
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={key}"
    payload = {"contents": [{"parts": [{"text": "Hello"}]}]}
    r = requests.post(url, json=payload)
    print(f"Status: {r.status_code}")
    print(f"Body: {r.text[:300]}")
except Exception as e:
    print(f"Error: {e}")

# Test 5: generateContent with Bearer
print("\n--- Test 5: generateContent with Bearer ---")
try:
    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent"
    headers = {"Authorization": f"Bearer {key}"}
    payload = {"contents": [{"parts": [{"text": "Hello"}]}]}
    r = requests.post(url, json=payload, headers=headers)
    print(f"Status: {r.status_code}")
    print(f"Body: {r.text[:300]}")
except Exception as e:
    print(f"Error: {e}")
