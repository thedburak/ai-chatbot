from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

while True:
    user_message = input("You: ")

    if user_message.lower() == "exit":
        print("Goodbye!")
        break

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=user_message
    )

    print(f"Gemini: {response.text}")