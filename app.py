from flask import Flask, render_template, request, jsonify
import random
import re

app = Flask(__name__)

# A completely different logic structure for the chatbot
INTENTS = [
    {
        "patterns": [r"\b(hi|hello|hey|greetings)\b"],
        "responses": ["Hello! How can I assist you today?", "Hi there! What's on your mind?"]
    },
    {
        "patterns": [r"\bhow are you\b"],
        "responses": ["I'm functioning perfectly, thank you! How are you doing?"]
    },
    {
        "patterns": [r"\b(name|who are you)\b"],
        "responses": ["I am a custom-built AI assistant created by you."]
    },
    {
        "patterns": [r"\b(help|support)\b"],
        "responses": ["I'm here to help! Please tell me what you need assistance with."]
    },
    {
        "patterns": [r"\b(bye|goodbye|see ya)\b"],
        "responses": ["Goodbye! Feel free to return if you need more help.", "Take care!"]
    },
    {
        "patterns": [r"\b(weather)\b"],
        "responses": ["I don't have access to live weather data right now, but I hope it's nice where you are!"]
    },
    {
        "patterns": [r"\b(joke|funny)\b"],
        "responses": [
            "Why do programmers prefer dark mode? Because light attracts bugs!",
            "How many programmers does it take to change a light bulb? None, that's a hardware problem."
        ]
    }
]

def get_response(user_input):
    user_input = user_input.lower()
    for intent in INTENTS:
        for pattern in intent["patterns"]:
            if re.search(pattern, user_input):
                return random.choice(intent["responses"])
    return "I'm not quite sure how to answer that. Could you try rephrasing?"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "")
    if not user_message:
        return jsonify({"error": "Empty message"}), 400
    
    bot_reply = get_response(user_message)
    return jsonify({"reply": bot_reply})

if __name__ == "__main__":
    # We will use port 5001 so it doesn't conflict with your friend's app on 5000
    app.run(debug=True, port=5001)
