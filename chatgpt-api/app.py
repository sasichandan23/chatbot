from flask import Flask, request, jsonify, render_template
import os
from openai import OpenAI

app = Flask(__name__)

# Initialize OpenAI client using environment variable
client = OpenAI(api_key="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")
# Store conversation history in memory (simple version)
conversation_history = []

@app.route("/")
def home():
    return render_template("index.html")  # index.html in templates/

@app.route("/api", methods=["POST"])
def chat_api():
    data = request.get_json()
    user_message = data.get("message", "").strip()

    if not user_message:
        return jsonify({"reply": "No message received"}), 400

    # Append user message to conversation
    conversation_history.append({"role": "user", "content": user_message})

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": m["role"], "content": m["content"]} for m in conversation_history]
        )

        bot_reply = response.choices[0].message.content
        # Append bot reply to conversation
        conversation_history.append({"role": "assistant", "content": bot_reply})

        return jsonify({"reply": bot_reply})

    except Exception as e:
        return jsonify({"reply": f"Error: {str(e)}"}), 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
