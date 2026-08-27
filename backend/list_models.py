import os
from dotenv import load_dotenv
load_dotenv()
from google import genai

key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=key)

print("Listing all available models for this key:")
for m in client.models.list():
    print(f"Name: {m.name}")
