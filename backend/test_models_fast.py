import os
import time
from dotenv import load_dotenv
load_dotenv()
from google import genai

key = os.getenv("GEMINI_API_KEY")
print("Initializing client...")
client = genai.Client(api_key=key)

for m in ["gemini-2.5-flash", "gemini-3.6-flash", "gemini-3.7-flash", "gemini-flash-latest"]:
    print(f"\nTesting {m}...")
    t0 = time.time()
    try:
        resp = client.models.generate_content(
            model=m,
            contents="Say 'System online' in 3 words."
        )
        print(f"[{m}] SUCCESS in {time.time()-t0:.2f}s: {resp.text}")
    except Exception as e:
        print(f"[{m}] ERROR: {e}")
