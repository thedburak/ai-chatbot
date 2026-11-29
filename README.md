# 🤖 AI Chatbot

A simple terminal chatbot powered by Google's **Gemini API**. Type a message, get a response from the AI, and keep chatting until you type `exit`.

## ✨ Features

- Chat with Gemini directly from your terminal
- Continuous conversation loop
- API key kept safe in a `.env` file (never committed)

## 🛠️ Tech

- Python
- [Google GenAI SDK](https://pypi.org/project/google-genai/)
- python-dotenv

## ▶️ How to run

1. Clone the repo and create a virtual environment:
   ```bash
   python -m venv .venv
   ```
2. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Get a free API key from [Google AI Studio](https://aistudio.google.com/app/apikey) and create a `.env` file:
   ```
   GEMINI_API_KEY=your-api-key
   ```
4. Run the chatbot:
   ```bash
   python main.py
   ```

## 💬 Example

```
Chat with Gemini! Type 'exit' to quit.
You: Hello
Gemini: Hello! How can I help you today?
You: exit
Goodbye!
```
