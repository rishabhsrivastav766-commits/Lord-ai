import os
from flask import Flask, render_template, request, jsonify
from openai import OpenAI

app = Flask(__name__)

SYSTEM_PROMPT = (
    "You are LORD AI, a helpful bilingual assistant. "
    "Reply in Hindi, English, or a natural mix depending on the user's message. "
    "Be clear, respectful, and age-appropriate."
)

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/chat")
def chat():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return jsonify({"error": "The server owner has not configured the API key yet."}), 503

    data = request.get_json(silent=True) or {}
    message = (data.get("message") or "").strip()
    if not message:
        return jsonify({"error": "Please type a message."}), 400
    if len(message) > 8000:
        return jsonify({"error": "Message is too long."}), 400

    try:
        client = OpenAI(api_key=api_key)
        response = client.responses.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
            instructions=SYSTEM_PROMPT,
            input=message
        )
        return jsonify({"reply": response.output_text})
    except Exception:
        app.logger.exception("Chat request failed")
        return jsonify({"error": "LORD AI couldn't respond. Check the server configuration and API account."}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")))
