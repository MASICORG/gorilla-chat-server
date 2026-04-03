from flask import Flask, request, jsonify
import json, os

app = Flask(__name__)
DB_FILE = "database.json"

if os.path.exists(DB_FILE):
    with open(DB_FILE, "r") as f:
        db = json.load(f)
else:
    db = {"users": {}, "messages": {}}

def save():
    with open(DB_FILE, "w") as f:
        json.dump(db, f, indent=2)

@app.route("/register", methods=["POST"])
def register():
    username = request.json["username"]
    if username not in db["users"]:
        db["users"][username] = {"avatar": None}
        save()
    return jsonify({"status": "ok"})

@app.route("/users")
def users():
    return jsonify(list(db["users"].keys()))

@app.route("/send", methods=["POST"])
def send():
    data = request.json
    u1 = data["from"]
    u2 = data["to"]

    key = "_".join(sorted([u1, u2]))

    if key not in db["messages"]:
        db["messages"][key] = []

    db["messages"][key].append({
        "from": u1,
        "text": data["text"]
    })

    save()
    return jsonify({"status": "ok"})

@app.route("/get", methods=["POST"])
def get():
    u1 = request.json["user"]
    u2 = request.json["with"]

    key = "_".join(sorted([u1, u2]))
    return jsonify(db["messages"].get(key, []))

app.run(host="0.0.0.0", port=10000)