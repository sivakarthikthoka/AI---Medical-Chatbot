
from flask import Flask, render_template, request, jsonify, session
from uuid import uuid4

from chatbot import get_response
from database import (
    create_table,
    save_message,
    get_history,
    clear_history
)

app = Flask(__name__)

# Required for maintaining browser sessions
app.secret_key = "change-this-to-a-long-random-secret"


@app.before_request
def initialize_session():

    if "session_id" not in session:
        session["session_id"] = str(uuid4())


@app.route("/")
def home():

    return render_template("index.html")


# Send and receive chatbot messages
@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    name = data.get("name", "User")
    age = data.get("age", "")
    gender = data.get("gender", "")
    message = data.get("message", "").strip()

    if not message:
        return jsonify({"error": "Message cannot be empty"}), 400

    session_id = session["session_id"]

    # Save user message
    save_message(session_id, "user", message)

    # Generate chatbot response
    response = get_response(name, message, age, gender)

    # Save chatbot response
    save_message(session_id, "bot", response)

    return jsonify({
        "response": response
    })


# Retrieve previous conversations
@app.route("/history", methods=["GET"])
def history():

    session_id = session["session_id"]

    messages = get_history(session_id)

    return jsonify({
        "history": messages
    })


# Clear conversation history
@app.route("/clear", methods=["POST"])
def clear():

    session_id = session["session_id"]

    clear_history(session_id)

    return jsonify({
        "message": "Chat history cleared successfully"
    })


if __name__ == "__main__":

    create_table()

    app.run(debug=True)
