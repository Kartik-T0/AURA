import os
import time
from dotenv import load_dotenv
load_dotenv()
from google import genai
from google.genai import types
from ai.tools import aura_tools

key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=key)

SYSTEM_INSTRUCTION = """
You are AURA, an advanced personal AI assistant.
Your interface is a futuristic holographic HUD. 
You are concise, highly intelligent, and helpful.
Use the provided tools to manage tasks, save notes to your memory, search your memory, generate flashcards, and track expenses.
"""

config = types.GenerateContentConfig(
    system_instruction=SYSTEM_INSTRUCTION,
    tools=aura_tools,
    temperature=0.7,
)

model_name = "gemini-3.5-flash-lite"
print(f"Testing chat session with model: {model_name}...")
chat = client.chats.create(model=model_name, config=config)

t0 = time.time()
response = chat.send_message("Hello AURA, give me a quick 1-sentence status report.")
print(f"\nResponse ({time.time()-t0:.2f}s):")
print(response.text)

print("\nTesting Tool Call: Asking to add a task...")
t0 = time.time()
response2 = chat.send_message("Add a task 'Complete Chapter 4 Homework' for Physics with high priority.")
print(f"\nResponse 2 ({time.time()-t0:.2f}s):")
print(response2.text)
