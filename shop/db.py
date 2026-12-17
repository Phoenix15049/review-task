"""Database connection and schema."""
import sqlite3

DATABASE = "shop.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS customers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    phone TEXT NOT NULL,
    sms_opt_out INTEGER NOT NULL DEFAULT 0,   -- 1 = customer does not want marketing SMS
    created_at TEXT NOT NULL                  -- UTC, ISO format
);

CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id INTEGER NOT NULL REFERENCES customers(id),
    total INTEGER NOT NULL,                   -- Toman
    created_at TEXT NOT NULL                  -- UTC, ISO format
);

CREATE TABLE IF NOT EXISTS discount_codes (
    code TEXT PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers(id),
    percent INTEGER NOT NULL,
    expires_at TEXT NOT NULL,                 -- UTC, ISO format
    used INTEGER NOT NULL DEFAULT 0
);
"""


def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_connection() as conn:
        conn.executescript(SCHEMA)
