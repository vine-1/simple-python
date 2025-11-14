import os
from flask import Flask, render_template, request, jsonify
from src.db import get_db_client

app = Flask(__name__, static_folder='static', template_folder='templates')

# Read MONGODB_URI from env (set in Jenkins / ECS task)
MONGO_URI = os.getenv("MONGODB_URI", None)
DB_NAME = os.getenv("DB_NAME", "demo_db")
COLLECTION = os.getenv("COLLECTION", "items")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/items', methods=['GET'])
def list_items():
    client = get_db_client(MONGO_URI)
    items = list(client[DB_NAME][COLLECTION].find({}, {"_id": 0}))
    client.close()
    return jsonify(items)

@app.route('/api/items', methods=['POST'])
def add_item():
    data = request.json or {}
    name = data.get('name')
    if not name:
        return jsonify({"error": "name is required"}), 400

    client = get_db_client(MONGO_URI)
    client[DB_NAME][COLLECTION].insert_one({"name": name})
    client.close()
    return jsonify({"status": "ok", "name": name}), 201

if __name__ == "__main__":
    # for local dev
    app.run(host="0.0.0.0", port=5000)
