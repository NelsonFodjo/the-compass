""" This file sets up the database for The Compass.
    It creates the connection to compass.db and creates all three tables.
    Every other file imports get_connection() from here.
 """

import os
import sqlite3
DB_PATH = os.path.join(os.path.dirname(__file__), "compass.db")
# DB_PATH is the variable for the database file.
# we will use this variable whenever we need to connect to the database, 
# so if we ever want to change the location or name of the file, we only have to change it here.

def get_connection():
    """This function opens the database file called compass.db
    If the file does not exist, sqlite3 will create it automatically
      and  returns the connection so other functions can use it
    """
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def create_tables():
    """ This function creates the 3 tables student, navigator_courses, and matches inside the database
     IF NOT EXISTS means: only create the table if it is not already there
     """

    connection = get_connection()
    cursor = connection.cursor()

    # Table 1: This table stores every student who registers
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            degree TEXT NOT NULL,
            intake_month TEXT NOT NULL,
            intake_year INTEGER NOT NULL,
            gender TEXT NOT NULL,
            role TEXT NOT NULL,
            capacity INTEGER DEFAULT 0 CHECK (capacity <= 5)
        )
    """)

    # Table 2 : This table stores the courses each Navigator can teach
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS navigator_courses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            navigator_id INTEGER,
            course_name TEXT NOT NULL,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (navigator_id) REFERENCES students (id)
        )
    """)

    # Table 3 : This table stores all matches made between navigator and pathfinders
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS matches (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            pathfinder_id INTEGER NOT NULL,
            navigator_id INTEGER  NOT NULL,
            course_name_id TEXT NOT NULL,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (pathfinder_id) REFERENCES students (id),
            FOREIGN KEY (navigator_id) REFERENCES students (id),
            FOREIGN KEY (course_name_id) REFERENCES navigator_courses (id)
        )
    """)

    # Save the changes and close the connection
    connection.commit()
    connection.close()
