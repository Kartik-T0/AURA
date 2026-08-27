import os
import time
from dotenv import load_dotenv
load_dotenv()
from google import genai
from google.genai import types

key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=key)

for m in ["gemini-3.6-flash", "gemini-3.7-flash", "gemini-flash-latest"]:
    print(f"\n--- Testing Model: {m} ---")
    t0 = time.time()
    try:
        resp = client.models.generate_content(
            model=m,
            contents="Say 'System online and operational!' in one short sentence."
        )
        print(f"[{m}] SUCCESS in {time.time()-t0:.2f}s:")
        print(f"  -> {resp.text}")
    except Exception as e:
        print(f"[{m}] FAILED: {e}")
