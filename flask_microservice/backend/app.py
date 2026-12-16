import os

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request
from pymongo import MongoClient

load_dotenv()

mongo_uri = os.getenv("MONGO_URI")
if not mongo_uri:
    raise RuntimeError("MONGO_URI is not configured.")

mongo_client = MongoClient(mongo_uri)
collection = mongo_client.test.micro_users
app = Flask(__name__)


@app.route("/")
def home():
    total_users = collection.count_documents({})
    return render_template("dashboard.html", total_users=total_users)


@app.route("/submit", methods=["POST"])
def submit():
    username = request.form.get("username", "").strip()
    email = request.form.get("email", "").strip()
    if not username or not email:
        return jsonify({"error": "Username and email are required."}), 400

    result = collection.insert_one({
        "username": username,
        "email": email,
    })
    return jsonify({
        "message": "User registered.",
        "id": str(result.inserted_id),
    }), 201


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000, load_dotenv=False)
