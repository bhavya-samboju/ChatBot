from flask import Flask, request, jsonify, render_template_string
from dotenv import load_dotenv
from openai import OpenAI
import os

# Load .env file
load_dotenv()

# OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>🤖 Chatbot</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #f2f2f7;
            display: flex;
            justify-content: center;
            padding-top: 50px;
        }
        #chat-container {
            width: 500px;
            background-color: #ffffff;
            border-radius: 15px;
            padding: 20px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        }
        #chat {
            height: 400px;
            overflow-y: auto;
            border: 1px solid #ddd;
            padding: 10px;
            border-radius: 10px;
            background-color: #fafafa;
            margin-bottom: 15px;
        }
        .user-msg {
            text-align: right;
            color: white;
            background-color: #007bff;
            display: inline-block;
            padding: 8px 12px;
            margin: 5px 0;
            border-radius: 15px 15px 0 15px;
        }
        .bot-msg {
            text-align: left;
            color: black;
            background-color: #e5e5ea;
            display: inline-block;
            padding: 8px 12px;
            margin: 5px 0;
            border-radius: 15px 15px 15px 0;
        }
        input[type="text"] {
            width: 80%;
            padding: 10px;
            border-radius: 20px;
            border: 1px solid #ccc;
            outline: none;
        }
        button {
            padding: 10px 15px;
            border-radius: 20px;
            border: none;
            background-color: #007bff;
            color: white;
            cursor: pointer;
        }
        button:hover {
            background-color: #0056b3;
        }
    </style>
</head>
<body>
    <div id="chat-container">
        <h2 style="text-align:center;">🤖 Chatbot</h2>
        <div id="chat"></div>
        <input id="msg" type="text" placeholder="Type your message..." />
        <button onclick="sendMsg()">Send</button>
    </div>

<script>
async function sendMsg() {
    const msgInput = document.getElementById("msg");
    const msg = msgInput.value.trim();
    if (!msg) return;

    const chatDiv = document.getElementById("chat");
    chatDiv.innerHTML += `<div class="user-msg">${msg}</div>`;

    const res = await fetch("/chat", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({message: msg})
    });

    const data = await res.json();
    chatDiv.innerHTML += `<div class="bot-msg">${data.reply}</div>`;

    msgInput.value = "";
    chatDiv.scrollTop = chatDiv.scrollHeight;  // Auto scroll
}
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_PAGE)

@app.route("/chat", methods=["POST"])
def chat():
    user_msg = request.json.get("message")

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": user_msg}
        ]
    )

    reply = response.choices[0].message.content
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)
