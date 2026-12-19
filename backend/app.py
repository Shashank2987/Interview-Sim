
from flask import Flask, request, jsonify
from flask_cors import CORS

from services.ai_service import generate_response

app = Flask(__name__)

CORS(app, origins=["http://localhost:5173"])


@app.route("/")
# (Health Check, return 200 HTTP)
def home():
    return {
        "message": "AI Interview Platform API running"
    }



@app.route("/api/test-ai", methods=["POST"])
def test_ai():

    prompt = """
    Generate ONE intermediate-level C++ OOP interview question.

    Return:
    1. Question
    2. Difficulty
    3. Topic
    4. What concepts the candidate should demonstrate

    Do not return a heading alone.
    Generate an actual technical question.
    """

    try:
        answer = generate_response(prompt)

        print("GROQ RAW RESPONSE:", repr(answer))

        return jsonify({
            "success": True,
            "response": answer
        })

    except Exception:
        app.logger.exception("Groq API request failed")
        return jsonify({
            "success": False,
            "error": "AI service request failed"
        }), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
