# This file sets up the database for The Compass.
# It creates the connection to compass.db and creates all three tables.
# Every other file imports get_connection() from here.

import sqlite3


def get_connection():
    # This function opens the database file called compass.db
    # If the file does not exist, sqlite3 will create it automatically
    # It returns the connection so other functions can use it

    connection = sqlite3.connect("compass.db")
    return connection


def create_tables():
    # This function creates the 3 tables inside the database
    # IF NOT EXISTS means: only create the table if it is not already there
    # This makes it safe to call every time the app starts

    connection = get_connection()
    cursor = connection.cursor()

    # Table 1 — stores every student who registers
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            degree TEXT NOT NULL,
            intake_month TEXT NOT NULL,
            intake_year INTEGER NOT NULL,
            gender TEXT NOT NULL,
            role TEXT NOT NULL,
            capacity INTEGER
        )
    """)

    # Table 2 — stores the courses each Navigator can teach
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS navigator_courses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER,
            course_name TEXT NOT NULL
        )
    """)

    # Table 3 — stores every match between a Pathfinder and a Navigator
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS matches (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            pathfinder_id INTEGER,
            navigator_id INTEGER,
            course_name TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            status TEXT 
        )
    """)

    # Save the changes and close the connection
    connection.commit()
    connection.close()
