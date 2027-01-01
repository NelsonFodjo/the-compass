# =============================================================
# pathfinder.py — The Compass
# All Pathfinder-specific functions.
# Owner: Bright-Angel Kalungi
# Branch: feature/pathfinder
# =============================================================

from database import get_connection
from models import Student
from utils import (
    print_success, print_error, print_info, print_divider
)


def list_all_courses():
    """
    Returns all distinct course names across all Navigators who still
    have capacity, as a sorted list of strings. Pathfinders pick from
    this list by number instead of typing a course name.
    """
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT DISTINCT nc.course_name
            FROM navigator_courses nc
            JOIN students s ON s.id = nc.student_id
            WHERE s.role IN ('Navigator', 'Both')
            AND (
                SELECT COUNT(*)
                FROM matches m
                WHERE m.navigator_id = s.id
                AND m.status = 'active'
            ) < s.capacity
            ORDER BY nc.course_name
        """)
        rows = cursor.fetchall()
        conn.close()
        return [r["course_name"] for r in rows]
    except Exception as e:
        print_error(f"Could not load courses: {e}")
        return []


def print_label(label, value):
    # -------------------------------------------------------
    # Prints a label and value pair on the same line.
    # Use in profile displays and match result cards.
    # Example: print_label("Name", "Kwame Asante")
    #   prints →   Name        : Kwame Asante
    # -------------------------------------------------------
    print(f"  {label:<12}: {value}")


def search_navigators(course_name):
    # -------------------------------------------------------
    # The heart of The Compass.
    # Finds all Navigators who:
    #   1. Have listed a course matching course_name
    #   2. Still have available capacity
    #      (active match count < their capacity)
    #
    # Uses LOWER() on both sides so "python" matches "Python".
    # Uses LIKE with wildcards so "web" matches
    #   "Introduction to Front-End Web Development".
    #
    # course_name: string typed by the Pathfinder
    # Returns: a list of Student objects (may be empty)
    # -------------------------------------------------------
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT DISTINCT
                s.id,
                s.name,
                s.email,
                s.degree,
                s.intake_month,
                s.intake_year,
                s.gender,
                s.role,
                s.capacity
            FROM students s
            JOIN navigator_courses nc ON nc.student_id = s.id
            WHERE LOWER(nc.course_name) LIKE LOWER(?)
            AND s.role IN ('Navigator', 'Both')
            AND (
                SELECT COUNT(*)
                FROM matches m
                WHERE m.navigator_id = s.id
                AND m.status = 'active'
            ) < s.capacity
        """, (f"%{course_name}%",))

        rows = cursor.fetchall()
        conn.close()

        # Convert each row into a Student object
        navigators = []
        for row in rows:
            navigator = Student(
                id           = row["id"],
                name         = row["name"],
                email        = row["email"],
                degree       = row["degree"],
                intake_month = row["intake_month"],
                intake_year  = row["intake_year"],
                gender       = row["gender"],
                role         = row["role"],
                capacity     = row["capacity"]
            )
            navigators.append(navigator)

        return navigators

    except Exception as e:
        print_error(f"Search failed: {e}")
        return []


def display_results(navigators):
    # -------------------------------------------------------
    # Prints a numbered list of Navigator profiles.
    # Called after search_navigators() returns results.
    # Shows name, email, degree, cohort, and remaining slots.
    #
    # navigators: a list of Student objects
    # Returns: nothing — just prints to the terminal
    # -------------------------------------------------------
    print_divider()
    print(f"  {len(navigators)} Navigator(s) found:\n")

    for i, nav in enumerate(navigators, start=1):
        print(f"  [{i}] {nav.name}")
        print_label("Email",  nav.email)
        print_label("Degree", nav.degree)
        print_label("Cohort", f"{nav.intake_month} {nav.intake_year}")

        # Show remaining capacity
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                SELECT COUNT(*) as active_count
                FROM matches
                WHERE navigator_id = ? AND status = 'active'
            """, (nav.id,))
            result = cursor.fetchone()
            conn.close()
            active    = result["active_count"]
            remaining = nav.capacity - active
            print_label("Slots", f"{remaining} of {nav.capacity} remaining")
        except Exception:
            pass

        print()


def log_match(pathfinder_id, navigator_id, course_name):
    # -------------------------------------------------------
    # Saves one row to the matches table when a Pathfinder
    # selects a Navigator.
    # After saving, displays the Navigator's contact details.
    #
    # pathfinder_id: integer ID of the Pathfinder
    # navigator_id:  integer ID of the selected Navigator
    # course_name:   the course they connected on
    # Returns: nothing — saves and prints
    # -------------------------------------------------------
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO matches
                (pathfinder_id, navigator_id, course_name, status)
            VALUES (?, ?, ?, 'active')
        """, (pathfinder_id, navigator_id, course_name))
        conn.commit()

        # Retrieve and display the Navigator's contact info
        cursor.execute("""
            SELECT name, email, degree, intake_month, intake_year
            FROM students
            WHERE id = ?
        """, (navigator_id,))
        nav = cursor.fetchone()
        conn.close()

        print_divider()
        print_success("Match recorded successfully!")
        print("\n  Your Navigator's contact details:\n")
        print_label("Name",   nav["name"])
        print_label("Email",  nav["email"])
        print_label("Degree", nav["degree"])
        print_label("Cohort", f"{nav['intake_month']} {nav['intake_year']}")
        print_divider()
        print_info("Reach out to your Navigator directly to arrange your first session.")

    except Exception as e:
        print_error(f"Could not log match: {e}")


def view_my_navigators(student_id):
    # -------------------------------------------------------
    # Shows all Navigators currently matched to this Pathfinder.
    # Queries matches where pathfinder_id = student_id
    # and status = 'active'.
    #
    # student_id: the integer ID of the logged-in Pathfinder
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
                s.intake_month,
                s.intake_year,
                m.course_name,
                m.timestamp
            FROM matches m
            JOIN students s ON s.id = m.navigator_id
            WHERE m.pathfinder_id = ?
            AND m.status = 'active'
            ORDER BY m.timestamp DESC
        """, (student_id,))

        rows = cursor.fetchall()
        conn.close()

        if not rows:
            print_info("You have no active Navigators at the moment.")
            return

        for i, row in enumerate(rows, start=1):
            print(f"\n  [{i}]")
            print_label("Name",    row["name"])
            print_label("Email",   row["email"])
            print_label("Degree",  row["degree"])





            
            print_label("Cohort",  f"{row['intake_month']} {row['intake_year']}")
            print_label("Course",  row["course_name"])
            print_label("Matched", row["timestamp"])

    except Exception as e:
        print_error(f"Could not retrieve Navigators: {e}")
