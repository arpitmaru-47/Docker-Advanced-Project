from flask import Blueprint, request, jsonify
from app.database import get_database 

api = Blueprint("api", __name__)

@api.route('/')
def home():
    return jsonify({
        "application": "Docker Flask MongoDB",
        "status": "running"
    })

@api.route("/health")
def health():
    try:
        db = get_database()

        return jsonify({
            "status": "healthy",
            "database": "connected"
        }), 200

    except Exception:
        return jsonify({
            "status": "unhealthy",
            "database": "disconnected"
        })

@api.route("/users", methods=["POST"])
def add_user():
    data = request.get_json(silent=True) or {}

    name = data.get("name")
    email = data.get("email")

    if not name or not email:
        return jsonify({
            "error": "Name and email are required"
        }), 400

    db = get_database()

    result = db.users.insert_one({
        "name": name,
        "email": email
    })

    return jsonify({
        "message": "User created",
    }), 201

@api.route("/users", methods=["GET"])
def get_users():
    db = get_database()

    users = list(
        db.users.find({}, {"_id": 0})
    )

    return jsonify(users), 200