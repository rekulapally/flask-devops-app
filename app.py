from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"message": "Welcome to DevOps Flask App"})

@app.route("/health")
def health():
    return jsonify({"status": "UP"})

@app.route("/users", methods=["GET"])
def get_users():
    return jsonify([
        {"id": 1, "name": "Divya"},
        {"id": 2, "name": "DevOps"}
    ])

@app.route("/add", methods=["POST"])
def add_user():
    data = request.get_json()
    return jsonify({"message": "User added", "data": data})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)