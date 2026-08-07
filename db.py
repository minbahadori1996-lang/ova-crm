"""
لایه‌ی دیتابیس Nova CRM (SQLite)
جایگزین leads.json / users.json قبلی — با مهاجرت خودکار داده‌های قدیمی
"""

import json
import os
import sqlite3
from contextlib import contextmanager
from datetime import datetime

DB_FILE = os.path.join(os.path.dirname(__file__), "nova.db")
LEGACY_LEADS_FILE = os.path.join(os.path.dirname(__file__), "leads.json")
LEGACY_USERS_FILE = os.path.join(os.path.dirname(__file__), "users.json")

_initialized = False


@contextmanager
def get_conn():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_db():
    global _initialized
    if _initialized:
        return

    first_time = not os.path.exists(DB_FILE)

    with get_conn() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS leads (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                business TEXT,
                challenge TEXT,
                score INTEGER DEFAULT 0,
                contact TEXT,
                status TEXT DEFAULT 'جدید',
                created_at TEXT
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                business TEXT,
                challenge TEXT,
                light TEXT,
                created_at TEXT
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY,
                value TEXT
            )
            """
        )

    _initialized = True

    if first_time:
        _migrate_legacy_json()


def _migrate_legacy_json():
    if os.path.exists(LEGACY_LEADS_FILE):
        try:
            with open(LEGACY_LEADS_FILE, "r", encoding="utf-8") as file:
                leads = json.load(file)
            with get_conn() as conn:
                for lead in leads:
                    conn.execute(
                        "INSERT INTO leads (name, business, challenge, score, contact, status, created_at) "
                        "VALUES (?,?,?,?,?,?,?)",
                        (
                            lead.get("name", ""),
                            lead.get("business", ""),
                            lead.get("challenge", ""),
                            lead.get("score", 0),
                            lead.get("contact", ""),
                            lead.get("status", "جدید"),
                            datetime.now().isoformat(timespec="seconds"),
                        ),
                    )
        except (json.JSONDecodeError, OSError):
            pass

    if os.path.exists(LEGACY_USERS_FILE):
        try:
            with open(LEGACY_USERS_FILE, "r", encoding="utf-8") as file:
                users = json.load(file)
            with get_conn() as conn:
                for user in users:
                    conn.execute(
                        "INSERT INTO users (name, business, challenge, light, created_at) VALUES (?,?,?,?,?)",
                        (
                            user.get("name", ""),
                            user.get("business", ""),
                            user.get("challenge", ""),
                            user.get("light", ""),
                            datetime.now().isoformat(timespec="seconds"),
                        ),
                    )
        except (json.JSONDecodeError, OSError):
            pass


# ---------------------------------------------------------------------------
# لیدها
# ---------------------------------------------------------------------------

def fetch_leads():
    init_db()
    with get_conn() as conn:
        rows = conn.execute("SELECT * FROM leads ORDER BY id DESC").fetchall()
    return [dict(row) for row in rows]


def insert_lead(lead):
    init_db()
    with get_conn() as conn:
        cursor = conn.execute(
            "INSERT INTO leads (name, business, challenge, score, contact, status, created_at) "
            "VALUES (?,?,?,?,?,?,?)",
            (
                lead.get("name", ""),
                lead.get("business", ""),
                lead.get("challenge", ""),
                lead.get("score", 0),
                lead.get("contact", ""),
                lead.get("status", "جدید"),
                datetime.now().isoformat(timespec="seconds"),
            ),
        )
        return cursor.lastrowid


def update_lead_row(lead_id, fields):
    init_db()
    with get_conn() as conn:
        conn.execute(
            "UPDATE leads SET name=?, business=?, challenge=?, score=?, contact=?, status=? WHERE id=?",
            (
                fields.get("name", ""),
                fields.get("business", ""),
                fields.get("challenge", ""),
                fields.get("score", 0),
                fields.get("contact", ""),
                fields.get("status", "جدید"),
                lead_id,
            ),
        )


def delete_lead_row(lead_id):
    init_db()
    with get_conn() as conn:
        conn.execute("DELETE FROM leads WHERE id=?", (lead_id,))


def clear_leads_table():
    init_db()
    with get_conn() as conn:
        conn.execute("DELETE FROM leads")


# ---------------------------------------------------------------------------
# کاربران (حافظه‌ی گفتگو برای تشخیص کاربر قدیمی)
# ---------------------------------------------------------------------------

def find_user_row(name):
    init_db()
    with get_conn() as conn:
        row = conn.execute(
            "SELECT * FROM users WHERE name=? ORDER BY id DESC LIMIT 1", (name,)
        ).fetchone()
    return dict(row) if row else None


def insert_user_row(user):
    init_db()
    with get_conn() as conn:
        conn.execute(
            "INSERT INTO users (name, business, challenge, light, created_at) VALUES (?,?,?,?,?)",
            (
                user.get("name", ""),
                user.get("business", ""),
                user.get("challenge", ""),
                user.get("light", ""),
                datetime.now().isoformat(timespec="seconds"),
            ),
        )


# ---------------------------------------------------------------------------
# تنظیمات (رمز عبور ادمین، اطلاعات برند)
# ---------------------------------------------------------------------------

def get_setting(key, default=None):
    init_db()
    with get_conn() as conn:
        row = conn.execute("SELECT value FROM settings WHERE key=?", (key,)).fetchone()
    return row["value"] if row else default


def set_setting(key, value):
    init_db()
    with get_conn() as conn:
        conn.execute(
            "INSERT INTO settings (key, value) VALUES (?, ?) "
            "ON CONFLICT(key) DO UPDATE SET value=excluded.value",
            (key, value),
        )
