import os
import requests
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("GEMINI_API_KEY").strip()
project_num = "1022698972416"

print(f"Key: {key[:15]}... Project: {project_num}")

# 1. Test google.genai with explicit vertexai=False
print("\n--- Test 1: google.genai with vertexai=False ---")
try:
    from google import genai
    client = genai.Client(api_key=key, http_options={"api_version": "v1beta"})
    resp = client.models.generate_content(model="gemini-2.0-flash", contents="Hi")
    print(f"Success: {resp.text}")
except Exception as e:
    print(f"Error 1: {e}")

# 2. Test google.genai with vertexai=True
print("\n--- Test 2: google.genai with vertexai=True ---")
try:
    from google import genai
    client = genai.Client(api_key=key, vertexai=True, project=project_num, location="us-central1")
    resp = client.models.generate_content(model="gemini-2.0-flash", contents="Hi")
    print(f"Success: {resp.text}")
except Exception as e:
    print(f"Error 2: {e}")

# 3. Test Vertex AI REST endpoint with key query parameter
print("\n--- Test 3: Vertex AI REST endpoint with key ---")
try:
    url = f"https://us-central1-aiplatform.googleapis.com/v1/projects/{project_num}/locations/us-central1/publishers/google/models/gemini-1.5-flash:generateContent?key={key}"
    payload = {"contents": [{"role": "user", "parts": [{"text": "Hello"}]}]}
    r = requests.post(url, json=payload)
    print(f"Status: {r.status_code}")
    print(f"Response: {r.text[:300]}")
except Exception as e:
    print(f"Error 3: {e}")

# 4. Test Vertex AI REST endpoint with x-goog-api-key header
print("\n--- Test 4: Vertex AI REST endpoint with x-goog-api-key ---")
try:
    url = f"https://us-central1-aiplatform.googleapis.com/v1/projects/{project_num}/locations/us-central1/publishers/google/models/gemini-1.5-flash:generateContent"
    headers = {"x-goog-api-key": key, "Content-Type": "application/json"}
    payload = {"contents": [{"role": "user", "parts": [{"text": "Hello"}]}]}
    r = requests.post(url, json=payload, headers=headers)
    print(f"Status: {r.status_code}")
    print(f"Response: {r.text[:300]}")
except Exception as e:
    print(f"Error 4: {e}")
