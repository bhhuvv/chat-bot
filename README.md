# 🤖 AI Chatbot using OpenAI GPT-5

A simple command-line AI chatbot built with Python and the latest OpenAI Responses API. The chatbot maintains conversation history and generates intelligent responses using GPT-5.

## Features

- 💬 Interactive command-line chatbot
- 🧠 Conversation memory
- ⚡ Powered by the latest OpenAI Responses API
- 🔒 Secure API key management using `.env`
- 🐍 Built with Python

---

## Project Structure

```
AI-Chatbot/
│
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/AI-Chatbot.git
cd AI-Chatbot
```

Replace `yourusername` with your GitHub username.

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Create a `.env` file

Create a file named `.env` in the project directory.

Add your OpenAI API key:

```env
OPENAI_API_KEY=your_api_key_here
```

You can obtain an API key from the OpenAI Platform.

---

## Run the chatbot

```bash
python main.py
```

Example:

```
🤖 AI Chatbot
Type 'q' to quit.

You: Hello!
Assistant: Hello! How can I help you today?

You: Tell me a joke.
Assistant: Why don't scientists trust atoms? Because they make up everything!

You: q
Goodbye! 👋
```

---

## Technologies Used

- Python 3
- OpenAI Python SDK
- GPT-5
- python-dotenv

---

## Notes

- Your `.env` file is ignored by Git, so your API key remains private.
- This project uses the latest OpenAI Responses API.

---

## License

This project is licensed under the MIT License.