import os
import certifi
from dotenv import load_dotenv
from flask import Flask, jsonify, request
from pymongo import MongoClient
from pymongo.errors import PyMongoError

load_dotenv()

app = Flask(__name__)
client = MongoClient(os.getenv("MONGO_URI"), tlsCAFile=certifi.where())
db = client[os.getenv("MONGO_DB", "todo_db")]
todo_collection = db["todo_items"]


@app.route("/submittodoitem", methods=["POST"])
def submit_todo_item():
    data = request.get_json(silent=True) or request.form
    item_name = (data.get("itemName") or "").strip()
    item_description = (data.get("itemDescription") or "").strip()

    if not item_name or not item_description:
        return (
            jsonify({"error": "Both itemName and itemDescription are required."}),
            400,
        )

    try:
        result = todo_collection.insert_one(
            {
                "itemName": item_name,
                "itemDescription": item_description,
            }
        )
        return (
            jsonify(
                {
                    "message": "To-Do item stored successfully",
                    "id": str(result.inserted_id),
                }
            ),
            201,
        )
    except PyMongoError as exc:
        return jsonify({"error": str(exc)}), 500


if __name__ == "__main__":
    app.run(port=5000, debug=True)
