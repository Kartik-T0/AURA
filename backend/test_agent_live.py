import os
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

model_name = "gemini-3.6-flash"
print(f"Testing chat with model: {model_name}...")
chat = client.chats.create(model=model_name, config=config)

response = chat.send_message("Hello AURA, give me a brief status check.")
print(f"\nResponse from AURA ({model_name}):")
print(response.text)

print("\nTesting Tool Call: Ask AURA to add a task...")
response2 = chat.send_message("Add a task to submit the physics report tomorrow with high priority.")
print(f"Response from AURA tool call:")
print(response2.text)
