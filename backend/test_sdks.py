import os
from dotenv import load_dotenv
load_dotenv()

key = os.getenv("GEMINI_API_KEY")
print(f"Testing with key: {key[:15]}...")

# Method 1: New google.genai SDK
print("\n--- Method 1: google.genai SDK ---")
try:
    from google import genai
    client = genai.Client(api_key=key)
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents="Say 'Hello from google-genai!'"
    )
    print(f"SUCCESS: {response.text}")
except Exception as e:
    print(f"FAILED google.genai: {e}")

# Method 2: Legacy google.generativeai SDK
print("\n--- Method 2: google.generativeai SDK ---")
try:
    import google.generativeai as legacy_genai
    legacy_genai.configure(api_key=key)
    model = legacy_genai.GenerativeModel("gemini-1.5-flash")
    response = model.generate_content("Say 'Hello from legacy SDK!'")
    print(f"SUCCESS: {response.text}")
except Exception as e:
    print(f"FAILED legacy: {e}")
