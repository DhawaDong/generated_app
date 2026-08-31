import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv

load_dotenv()

from config import Config
from db import init_db, close_db, list_items, create_item
from agents.assistant_agent import respond as assistant_respond


def create_app():
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(Config)
    os.makedirs(app.instance_path, exist_ok=True)
    init_db(app)

    app.teardown_appcontext(close_db)

    @app.route("/")
    def home():
        return render_template("index.html")

    @app.route("/items")
    def items():
        return render_template("items.html")

    @app.route("/assistant")
    def assistant():
        return render_template("assistant.html")

    @app.route("/api/items", methods=["GET"])
    def api_list_items():
        return jsonify({"items": list_items()})

    @app.route("/api/items", methods=["POST"])
    def api_create_item():
        data = request.get_json(silent=True) or {}
        title = (data.get("title") or "").strip()
        description = (data.get("description") or "").strip()
        if not title:
            return jsonify({"error": "title is required"}), 400
        create_item(title, description)
        return jsonify({"status": "ok"}), 201

    @app.route("/api/assistant/message", methods=["POST"])
    def api_assistant_message():
        data = request.get_json(silent=True) or {}
        message = (data.get("message") or "").strip()
        if not message:
            return jsonify({"error": "message is required"}), 400
        reply = assistant_respond(message)
        return jsonify({"reply": reply})

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
