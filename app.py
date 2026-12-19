from flask import Flask, render_template, request
from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# Gemini API setup
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Store chat messages
chat_history = []

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        user_message = request.form["message"]

        try:
            # Gemini response
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=f"""
You are Nova, a modern AI assistant created by Lakshya.

Rules:
- Keep responses clean and readable
- Use short paragraphs
- Use bullet points when helpful
- Format coding examples properly
- Avoid giant walls of text
- Be friendly but concise
- Explain technical concepts simply

User: {user_message}
"""
            )

            bot_response = response.text

        except Exception as e:
            bot_response = f"Error: {e}"

        # Save messages
        chat_history.append({
            "user": user_message,
            "bot": bot_response
        })

    return render_template(
        "index.html",
        chat_history=chat_history
    )

if __name__ == "__main__":
    app.run(debug=True)