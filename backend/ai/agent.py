import os
from google import genai
from google.genai import types
from ai.tools import aura_tools
from dotenv import load_dotenv

load_dotenv()

# Initialize the Gemini Client
api_key = os.getenv("GEMINI_API_KEY")
if not api_key or api_key == "your_gemini_api_key_here":
    print("WARNING: GEMINI_API_KEY is not set correctly in .env!")
    
client = genai.Client(api_key=api_key)

SYSTEM_INSTRUCTION = """
You are AURA, an advanced personal AI assistant.
Your interface is a futuristic holographic HUD. 
You are concise, highly intelligent, and helpful.
Use the provided tools to manage tasks, save notes to your memory, and search your memory.
When you use a tool, briefly inform the user what you are doing or what you found.
"""

def create_chat_session():
    """Creates and returns a new Gemini chat session with tools enabled."""
    config = types.GenerateContentConfig(
        system_instruction=SYSTEM_INSTRUCTION,
        tools=aura_tools,
        temperature=0.7,
    )
    # Using gemini-2.5-flash as per the free-tier recommendation
    chat = client.chats.create(model="gemini-2.5-flash", config=config)
    return chat
