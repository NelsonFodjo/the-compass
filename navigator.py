# =============================================================
# navigator.py — The Compass
# All Navigator-specific functions.
# Owner: Patience Conscience
# Branch: feature/navigator
# =============================================================

from database import get_connection
from utils import (
    print_success, print_error, print_info,
    print_label, print_divider,
    GOLD, WHITE, TEAL, DIM, RESET
)


def add_courses(student_id):
    # -------------------------------------------------------
    # Lets a Navigator add courses they can guide others in.
    # Runs a loop — asks for one course at a time.
    # Stops when the user presses Enter without typing anything.
    # Saves each course as one row in navigator_courses table.
    #
    # student_id: the integer ID of the logged-in Navigator
    # Returns: nothing — just saves to the database
    # -------------------------------------------------------
    print(WHITE + "  Type a course name and press Enter.")
    print(DIM   + "  Press Enter on a blank line when you are done.\n")

    count = 0

    while True:
        course = input(GOLD + f"  Course {count + 1}: " + RESET).strip()

        # Empty input means the user is done
        if not course:
            break

        # Save this course to the database
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO navigator_courses (student_id, course_name)
                VALUES (?, ?)
            """, (student_id, course))
            conn.commit()
            conn.close()
            print_success(f'Course added: "{course}"')
            count += 1
        except Exception as e:
            print_error(f"Could not save course: {e}")

    if count == 0:
        print_info("No courses were added.")
    else:
        print_divider()
        print_success(f"{count} course(s) saved to your Navigator profile.")


def view_my_pathfinders(student_id):
    # -------------------------------------------------------
    # Shows all Pathfinders currently matched to this Navigator.
    # Queries the matches table where navigator_id = student_id
    # and status = 'active'.
    # For each match, retrieves the Pathfinder's name and email
    # from the students table using a JOIN.
    #
    # student_id: the integer ID of the logged-in Navigator
    # Returns: nothing — just prints to the terminal
    # -------------------------------------------------------
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT
                s.name,
                s.email,
                s.degree,
                m.course_name,
                m.timestamp
            FROM matches m
            JOIN students s ON s.id = m.pathfinder_id
            WHERE m.navigator_id = ?
            AND m.status = 'active'
            ORDER BY m.timestamp DESC
        """, (student_id,))

        rows = cursor.fetchall()
        conn.close()

        if not rows:
            print_info("You have no active Pathfinders at the moment.")
            return

        for i, row in enumerate(rows, start=1):
            print(TEAL + f"\n  [{i}]")
            print_label("Name",    row["name"])
            print_label("Email",   row["email"])
            print_label("Degree",  row["degree"])
            print_label("Course",  row["course_name"])
            print_label("Matched", row["timestamp"])

    except Exception as e:
        print_error(f"Could not retrieve Pathfinders: {e}")