import os
from dotenv import load_dotenv
load_dotenv()

from google import genai

api_key = os.getenv("GEMINI_API_KEY")
print(f"API Key (first 10 chars): {api_key[:10]}...")

client = genai.Client(api_key=api_key)

# List available models
print("\n--- Available Models ---")
try:
    for model in client.models.list():
        if "gemini" in model.name.lower():
            print(f"  {model.name}")
except Exception as e:
    print(f"Error listing models: {e}")

# Test a simple generation
print("\n--- Testing Simple Generation ---")
models_to_try = ["gemini-2.0-flash", "gemini-1.5-flash", "gemini-1.5-pro", "gemini-pro"]
for model_name in models_to_try:
    try:
        print(f"Trying model: {model_name}...")
        response = client.models.generate_content(
            model=model_name,
            contents="Say hello in one sentence."
        )
        print(f"  SUCCESS! Response: {response.text}")
        break
    except Exception as e:
        print(f"  FAILED: {e}")
