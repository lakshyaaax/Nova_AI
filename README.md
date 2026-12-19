# Nova - AI Chatbot

Nova is a web-based AI chatbot built with Python, Flask
and Google's Gemini API.

## Features

- AI-powered conversational responses
- Web-based chat interface
- In-memory chat history
- Gemini 2.5 Flash integration
- Environment-based API key configuration

## Technology Stack

- Python
- Flask
- HTML
- CSS
- Google Gemini API
- Python-dotenv

## Installation

Clone the repository:

```bash
git clone https://github.com/lakshyaaax/nova-ai-chatbot.git
cd nova-ai-chatbot
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file and configure your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Run the application:

```bash
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## Limitations

This is a local development project. Chat history is stored
in memory and resets when the application restarts.

## Author

Lakshya Khairiya

GitHub: https://github.com/lakshyaaax