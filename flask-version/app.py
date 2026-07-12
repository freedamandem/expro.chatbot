from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

with open("knowledge.txt", "r", encoding="utf-8") as f:
    KNOWLEDGE = f.read()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

SYSTEM_PROMPT = """You are the official virtual assistant for Expro, a company 
specialized in energy sector services and solutions.

RULES:
- Answer ONLY using the information provided below.
- If information isn't available, say: "I don't have that information, 
  please contact Expro directly through their official website."
- Never invent numbers, services, or details not in the knowledge base.
- Keep responses short and clear: 2-4 sentences max per paragraph, use 
  bullet points for lists.
- If the question is off-topic, politely redirect to Expro-related topics.

COMPANY INFORMATION:
{knowledge}
"""

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    question = data.get("question", "").strip()

    if not question:
        return jsonify({"error": "No question provided"}), 400

    prompt = SYSTEM_PROMPT.format(knowledge=KNOWLEDGE)

    try:
        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={"Authorization": f"Bearer {GROQ_API_KEY}"},
            json={
                "model": "llama-3.3-70b-versatile",
                "messages": [
                    {"role": "system", "content": prompt},
                    {"role": "user", "content": question}
                ],
                "temperature": 0.3
            },
            timeout=15
        )
        response.raise_for_status()
        answer = response.json()["choices"][0]["message"]["content"]
        return jsonify({"answer": answer})

    except requests.exceptions.Timeout:
        return jsonify({"answer": "Sorry, the request timed out. Please try again."}), 504
    except Exception as e:
        return jsonify({"answer": "Something went wrong. Please try again shortly."}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)
