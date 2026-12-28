from flask import Flask, jsonify, render_template, request
from src.agent import TravelAssistantAgent

app = Flask(__name__)
agent = TravelAssistantAgent()


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@app.route("/ask", methods=["POST"])
def ask():
    try:
        payload = request.get_json(silent=True) or {}
        question = str(payload.get("question", "")).strip()
        employee_id = str(payload.get("employee_id", "")).strip()
        if not question:
            return jsonify({"error": "Please enter a question before submitting."}), 400
        return jsonify(agent.ask(question, employee_id=employee_id)), 200
    except Exception:
        return jsonify({"error": "An unexpected error occurred while processing your request."}), 500


@app.route("/clear", methods=["POST"])
def clear():
    agent.memory.clear()
    return jsonify({"status": "cleared"}), 200


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "service": "travel-policy-assistant-v4"}), 200


if __name__ == "__main__":
    app.run(debug=True, port=5002)
