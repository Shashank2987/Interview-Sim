from routes.auth_routes import auth_bp
import os
from dotenv import load_dotenv
from extensions import db
from services.interview_engine import start_interview
from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from services.ai_service import generate_response
from models import TokenBlocklist
from datetime import timedelta

app = Flask(__name__)

load_dotenv()

app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY")
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(hours=1)

jwt = JWTManager(app)
@jwt.token_in_blocklist_loader
def check_if_token_revoked(jwt_header, jwt_payload):
    jti = jwt_payload["jti"]

    token = TokenBlocklist.query.filter_by(jti=jti).first()

    return token is not None


app.config["SQLALCHEMY_DATABASE_URI"] = (
    f"mysql+pymysql://{os.getenv('DB_USER')}:"
    f"{os.getenv('DB_PASSWORD')}@"
    f"{os.getenv('DB_HOST')}:"
    f"{os.getenv('DB_PORT')}/"
    f"{os.getenv('DB_NAME')}"
)

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)
import models
CORS(app, origins=["http://localhost:5173"])
app.register_blueprint(auth_bp, url_prefix="/api/auth")

@app.route("/")
# (Health Check, return 200 HTTP)
def home():
    return {
        "message": "Platform API running"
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

@app.route("/api/interview/start", methods=["POST"])
def create_interview():

    data = request.get_json(silent=True) or {}

    required_fields = [
        "role",
        "experience",
        "difficulty",
        "interview_type",
        "total_questions"
    ]

    for field in required_fields:
        if field not in data:
            return jsonify({
                "error": f"{field} is required"
            }), 400

    if not all(
        isinstance(data[field], str) and data[field].strip()
        for field in required_fields[:4]
    ):
        return jsonify({
            "error": "Configuration values must be non-empty strings"
        }), 400

    count = data["total_questions"]

    if type(count) is not int or not 1 <= count <= 15:
        return jsonify({
            "error": "Question count must be between 1 and 15"
        }), 400

    try:
        interview = start_interview(
            role=data["role"].strip(),
            experience=data["experience"].strip(),
            difficulty=data["difficulty"].strip(),
            interview_type=data["interview_type"].strip(),
            total_questions=count
        )

        return jsonify({
            "success": True,
            "interview": interview
        })

    except Exception:
        app.logger.exception("Interview generation failed")

        return jsonify({
            "success": False,
            "error": "Could not generate interview"
        }), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)


