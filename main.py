from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

client = OpenAI()

SYSTEM_PROMPT = """
You are a helpful, friendly, and knowledgeable AI assistant.
Provide accurate, clear, and concise answers.
"""

# Conversation history
message_buffer = []

while True:
    user_input = input("You: ")

    if user_input.lower() in ["q", "quit", "exit"]:
        print("Goodbye!")
        break

    # Save user message
    message_buffer.append({
        "role": "user",
        "content": user_input
    })

    # Generate response
    response = client.responses.create(
        model="gpt-5",
        instructions=SYSTEM_PROMPT,
        input=message_buffer,
        max_output_tokens=500
    )

    assistant_reply = response.output_text

    # Save assistant reply
    message_buffer.append({
        "role": "assistant",
        "content": assistant_reply
    })

    print(f"\nAssistant: {assistant_reply}\n")