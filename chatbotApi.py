from flask import Flask, request,jsonify
from  flask_cors import CORS
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()
GROQ_API_KEY = os.getenv('ApiKey')

app = Flask(__name__)
CORS(app)

client = Groq(api_key=GROQ_API_KEY)

@app.route('/chat', methods=["POST"])
def chat():
    try:
        data = request.json
        user_message = data.get("message", "")
        chat_history = data.get("chatHistory", [])

        messages = [
            {"role": "system", "content": "You are a helpful AI assistant. Reply in detail."},
            *chat_history,
            {"role":"user", "content":user_message}
        ]

        response = client.chat.completions.create(
            model="llama3-70b-8192",
            messages=messages,
            max_tokens=5000,
            temperature=1.2,
        )

        returned_val = response.choices[0].message.content
        return jsonify({"response":returned_val})

    except Exception as e:
        return jsonify({"error":str(e)}),500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
