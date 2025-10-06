from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# In-memory data
posts = []
users = {"test@test.com": "1234"}
sessions = set()

@app.route("/api/login", methods=["POST"])
def login():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    if email in users and users[email] == password:
        sessions.add(email)
        return jsonify({"message": "Login successful"}), 200
    return jsonify({"message": "Invalid credentials"}), 401


@app.route("/api/logout", methods=["POST"])
def logout():
    data = request.get_json()
    email = data.get("email")

    if email in sessions:
        sessions.remove(email)
        return jsonify({"message": "Logged out"}), 200
    return jsonify({"message": "Not logged in"}), 400


@app.route("/api/posts", methods=["POST"])
def add_post():
    data = request.get_json()
    email = data.get("email")
    content = data.get("content")

    if email not in sessions:
        return jsonify({"message": "Unauthorized"}), 401

    posts.append({"email": email, "content": content})
    return jsonify({"message": "Post added"}), 201


@app.route("/api/posts", methods=["GET"])
def get_posts():
    return jsonify(posts), 200


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
