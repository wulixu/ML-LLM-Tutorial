import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load environment variables from .env file
load_dotenv()


def gen_client():
    """Generate and return a Gemini API client"""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in .env file")
    return genai.Client(api_key=api_key)


client = gen_client()

# Use the latest available model
MODEL = "gemini-3-flash-preview"


# Simple text generation
def generate_text(prompt):
    """Generate text using Gemini API"""
    tools = [
        types.Tool(googleSearch=types.GoogleSearch()),
    ]
    generate_content_config = types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(thinking_level="HIGH", ),
        tools=tools,
    )
    response = client.models.generate_content_stream(
        model=MODEL,
        contents=prompt,
        # temperature=0.7,
        config=generate_content_config)

    for chunk in response:
        print(chunk.text, end="")
    # return response.text


def chat_with_gemini():
    chat = client.chats.create(model=MODEL)
    print("Starting chat with Gemini (type 'exit' or 'quit' to stop)\n")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        if not user_input:
            continue

        response = chat.send_message_stream(user_input)
        print("Gemini: ", end="")
        for chunk in response:
            print(chunk.text, end="")
        print()


# Example usage
if __name__ == "__main__":
    # Example 1: Simple text generation
    prompt = ["Explain how AI works"]
    generate_text(prompt)
    print("\n" + "=" * 50 + "\n")

    # Example 2: Uncomment to start chat
    chat_with_gemini()
