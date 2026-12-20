import os
import json

from dotenv import load_dotenv
from google import genai
from google.genai import types

from tools import web_search, calculator, read_file

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Register available tools
tools = [
    web_search,
    calculator,
    read_file
]

chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        tools=tools,
        automatic_function_calling=types.AutomaticFunctionCallingConfig(
            maximum_remote_calls=5
        )
    )
)

print("================================")
print("       MULTI-TOOL AI AGENT")
print("================================")

print("Available tools:")
print("1. Web Search")
print("2. Calculator")
print("3. File Reader")
print("Type exit to stop.")

while True:

    question = input("\nYou: ")

    if question.lower().strip() == "exit":
        print("Goodbye!")
        break

    try:
        response = chat.send_message(question)

        print("\nAI AGENT:")
        print(response.text)

    except Exception as e:
        print("Error:", e)