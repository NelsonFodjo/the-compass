# =============================================================
# database.py — The Compass
# Handles all database setup.
# Creates the connection to compass.db and defines all tables.
# Every other file imports get_connection() from here.
# Rule: no other file writes CREATE TABLE statements.
# Owner: Leatitia Mizero
# Branch: feature/database-and-utils
# =============================================================

import sqlite3
import os

# Path to the database file — sits in the same folder as the scripts
DB_PATH = os.path.join(os.path.dirname(__file__), "compass.db")


def get_connection():
    # -------------------------------------------------------
    # Opens a connection to compass.db and returns it.
    # Creates the file automatically if it does not exist yet.
    # Call this at the start of every function that needs
    # to read or write data. Always close it when done.
    # -------------------------------------------------------
    conn = sqlite3.connect(DB_PATH)
    # This makes rows behave like dictionaries
    # so you can access columns by name: row["name"]
    # instead of by index: row[1]
    conn.row_factory = sqlite3.Row
    return conn


def create_tables():
    # -------------------------------------------------------
    # Creates the three tables if they do not already exist.
    # Uses IF NOT EXISTS so it is safe to call every time
    # the app starts — it will never overwrite existing data.
    # Called once at the top of run() in main.py.
    # -------------------------------------------------------
    conn = get_connection()
    cursor = conn.cursor()

    # ── Table 1: students ───────────────────────────────────
    # Stores every registered user.
    # role can be: "Navigator", "Pathfinder", or "Both"
    # capacity is how many Pathfinders a Navigator will guide (1-5)
    # capacity defaults to 0 for Pathfinder-only accounts
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            name          TEXT NOT NULL,
            email         TEXT NOT NULL UNIQUE,
            degree        TEXT NOT NULL,
            intake_month  TEXT NOT NULL,
            intake_year   INTEGER NOT NULL,
            gender        TEXT NOT NULL,
            role          TEXT NOT NULL,
            capacity      INTEGER DEFAULT 0
        )
    """)

    # ── Table 2: navigator_courses ──────────────────────────
    # Links each Navigator to the courses they can guide.
    # One row per course per Navigator.
    # student_id is a foreign key pointing to students.id
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS navigator_courses (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id  INTEGER NOT NULL,
            course_name TEXT NOT NULL,
            FOREIGN KEY (student_id) REFERENCES students (id)
        )
    """)

    # ── Table 3: matches ────────────────────────────────────
    # Records every Pathfinder-to-Navigator connection.
    # Both IDs are foreign keys pointing to students.id
    # timestamp is recorded automatically when the row is created
    # status is "active" for now — ratings come in v2
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS matches (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            pathfinder_id   INTEGER NOT NULL,
            navigator_id    INTEGER NOT NULL,
            course_name     TEXT NOT NULL,
            timestamp       DATETIME DEFAULT CURRENT_TIMESTAMP,
            status          TEXT DEFAULT 'active',
            FOREIGN KEY (pathfinder_id) REFERENCES students (id),
            FOREIGN KEY (navigator_id)  REFERENCES students (id)
        )
    """)

    conn.commit()
    conn.close()