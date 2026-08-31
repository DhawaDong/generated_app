import sqlite3
import os
from datetime import datetime

from flask import g, current_app


def get_db():
    if "db" not in g:
        os.makedirs(os.path.dirname(current_app.config["DATABASE_PATH"]), exist_ok=True)
        g.db = sqlite3.connect(current_app.config["DATABASE_PATH"])
        g.db.row_factory = sqlite3.Row
    return g.db


def close_db(e=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db(app):
    with app.app_context():
        db = get_db()
        db.executescript("""
            CREATE TABLE IF NOT EXISTS item (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                created_at TEXT NOT NULL
            );
        """)
        db.commit()


def list_items():
    db = get_db()
    rows = db.execute("SELECT * FROM item ORDER BY id DESC").fetchall()
    return [dict(r) for r in rows]


def create_item(title, description):
    db = get_db()
    db.execute(
        "INSERT INTO item (title, description, created_at) VALUES (?, ?, ?)",
        (title, description, datetime.now().isoformat()),
    )
    db.commit()
