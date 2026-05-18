# =============================================================
# navigator.py — The Compass
# All Navigator-specific functions.
# Owner: Patience Conscience
# Branch: feature/navigator
# =============================================================

from database import get_connection
from utils import (
    print_success, print_error, print_info,
    print_label, print_divider, print_section
)


def get_my_courses(student_id):
    # -------------------------------------------------------
    # Retrieves all courses a Navigator has listed.
    # Used internally by other functions in this file.
    #
    # student_id: the integer ID of the Navigator
    # Returns: a list of rows with "id" and "course_name"
    # -------------------------------------------------------
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT id, course_name
            FROM navigator_courses
            WHERE student_id = ?
            ORDER BY id ASC
        """, (student_id,))
        rows = cursor.fetchall()
        conn.close()
        return rows
    except Exception as e:
        print_error(f"Could not retrieve courses: {e}")
        return []


def view_my_courses(student_id):
    # -------------------------------------------------------
    # Prints the Navigator's current course list numbered.
    # Called from the course management menu.
    #
    # student_id: the integer ID of the Navigator
    # Returns: the list of rows so other functions can reuse it
    # -------------------------------------------------------
    courses = get_my_courses(student_id)

    print_divider()
    if not courses:
        print_info("You have not added any courses yet.")
    else:
        print(f"  Your current courses ({len(courses)} total):\n")
        for i, row in enumerate(courses, start=1):
            print(f"  [{i}] {row['course_name']}")
    print_divider()

    return courses


def add_new_courses(student_id):
    # -------------------------------------------------------
    # Lets a Navigator add new courses one by one.
    # Stops when the user presses Enter on a blank line.
    # Checks for duplicates before saving.
    #
    # student_id: the integer ID of the Navigator
    # Returns: nothing — saves to the database
    # -------------------------------------------------------
    print("\n  Type a course name and press Enter.")
    print("  Press Enter on a blank line when you are done.\n")

    count = 0

    while True:
        course = input(f"  Course {count + 1}: ").strip()

        if not course:
            break

        # Check for duplicates
        existing = get_my_courses(student_id)
        already_listed = any(
            row["course_name"].lower() == course.lower()
            for row in existing
        )

        if already_listed:
            print_error(f'"{course}" is already in your list. Skipping.')
            continue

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
        print_info("No new courses were added.")
    else:
        print_divider()
        print_success(f"{count} course(s) added to your Navigator profile.")


def edit_course(student_id):
    # -------------------------------------------------------
    # Lets a Navigator rename one of their listed courses.
    # Shows the current list, asks which to edit,
    # then asks for the new name and updates the database.
    #
    # student_id: the integer ID of the Navigator
    # Returns: nothing — updates the database
    # -------------------------------------------------------
    courses = view_my_courses(student_id)

    if not courses:
        return

    print("  Which course would you like to rename?")
    try:
        pick = int(input(f"  Enter number (1-{len(courses)}): ").strip())
        if pick < 1 or pick > len(courses):
            print_error("Invalid choice.")
            return
    except ValueError:
        print_error("Please enter a number.")
        return

    selected = courses[pick - 1]
    print_info(f'Editing: "{selected["course_name"]}"')

    new_name = input("  New course name: ").strip()

    if not new_name:
        print_error("Course name cannot be empty. No changes made.")
        return

    if new_name.lower() == selected["course_name"].lower():
        print_info("No change detected. Course name is the same.")
        return

    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE navigator_courses
            SET course_name = ?
            WHERE id = ?
        """, (new_name, selected["id"]))
        conn.commit()
        conn.close()
        print_success(f'Course renamed to "{new_name}".')
    except Exception as e:
        print_error(f"Could not update course: {e}")


def delete_course(student_id):
    # -------------------------------------------------------
    # Lets a Navigator remove one of their listed courses.
    # Shows the current list, asks which to delete,
    # then asks for confirmation before removing.
    #
    # student_id: the integer ID of the Navigator
    # Returns: nothing — deletes from the database
    # -------------------------------------------------------
    courses = view_my_courses(student_id)

    if not courses:
        return

    print("  Which course would you like to remove?")
    try:
        pick = int(input(f"  Enter number (1-{len(courses)}): ").strip())
        if pick < 1 or pick > len(courses):
            print_error("Invalid choice.")
            return
    except ValueError:
        print_error("Please enter a number.")
        return

    selected = courses[pick - 1]

    confirm = input(
        f'  Remove "{selected["course_name"]}"? (yes/no): '
    ).strip().lower()

    if confirm not in ["yes", "y"]:
        print_info("Deletion cancelled. No changes made.")
        return

    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            DELETE FROM navigator_courses
            WHERE id = ?
        """, (selected["id"],))
        conn.commit()
        conn.close()
        print_success(f'"{selected["course_name"]}" removed from your profile.')
    except Exception as e:
        print_error(f"Could not remove course: {e}")


def manage_courses(student_id):
    # -------------------------------------------------------
    # The course management menu — called from main.py.
    # Runs in a loop until the user goes back.
    #
    # [1] View my current courses
    # [2] Add new courses
    # [3] Edit a course name
    # [4] Remove a course
    # [5] Back to main menu
    #
    # student_id: the integer ID of the logged-in Navigator
    # Returns: nothing
    # -------------------------------------------------------
    while True:
        print_section("MANAGE MY COURSES")
        print("  [1] View my current courses")
        print("  [2] Add new courses")
        print("  [3] Edit a course name")
        print("  [4] Remove a course")
        print("  [5] Back to main menu")
        print_divider()

        choice = input("  Enter choice (1-5): ").strip()

        if choice == "1":
            view_my_courses(student_id)
            input("\n  Press Enter to continue.")

        elif choice == "2":
            add_new_courses(student_id)
            input("\n  Press Enter to continue.")

        elif choice == "3":
            edit_course(student_id)
            input("\n  Press Enter to continue.")

        elif choice == "4":
            delete_course(student_id)
            input("\n  Press Enter to continue.")

        elif choice == "5":
            break

        else:
            print_error("Invalid choice. Please enter a number between 1 and 5.")
            input("  Press Enter to continue.")


def view_my_pathfinders(student_id):
    # -------------------------------------------------------
    # Shows all Pathfinders currently matched to this Navigator.
    # Queries matches where navigator_id = student_id
    # and status = 'active'.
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
            print(f"\n  [{i}]")
            print_label("Name",    row["name"])
            print_label("Email",   row["email"])
            print_label("Degree",  row["degree"])
            print_label("Course",  row["course_name"])
            print_label("Matched", row["timestamp"])

    except Exception as e:
        print_error(f"Could not retrieve Pathfinders: {e}")