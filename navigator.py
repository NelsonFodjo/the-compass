import sqlite3
from database import get_connection


def add_courses(student_id):
    """
    Runs a loop that keeps asking the Navigator to type a course name.
    Saves each course to the navigator_courses table.
    """
    print("\n--- Add Courses You Can Guide ---")
    print("Type a course name and press Enter.")
    print("Press Enter alone (blank line) when you are finished.")

    total_courses_added = 0
    conn = get_connection()
    cursor = conn.cursor()

    while True:
        course_input = input("\nEnter course name: ").strip()

        if not course_input:
            break

        try:
            cursor.execute(
                "INSERT INTO navigator_courses (student_id, course_name) VALUES (?, ?)",
                (student_id, course_input)
            )
            conn.commit()
            print(f"Course added: {course_input}")
            total_courses_added += 1

        except sqlite3.Error as e:
            print(f"Database error adding course: {e}")

    print(f"\nFinished! Total courses added: {total_courses_added}")


def get_my_courses(student_id):
    """Returns a list of (id, course_name) tuples for this Navigator."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, course_name FROM navigator_courses WHERE student_id = ? ORDER BY id",
        (student_id,)
    )
    rows = cursor.fetchall()
    conn.close()
    return [(r["id"], r["course_name"]) for r in rows]


def view_my_courses(student_id):
    """Prints a numbered list of all courses this Navigator has listed."""
    courses = get_my_courses(student_id)
    if not courses:
        print("\n  You have not added any courses yet.")
        return courses

    print(f"\n  {'No.':<5} {'Course Name'}")
    print("  " + "-" * 35)
    for i, (cid, name) in enumerate(courses, start=1):
        print(f"  [{i}]  {name}")
    return courses


def edit_course(student_id):
    """Lets the Navigator rename one of their courses."""
    courses = view_my_courses(student_id)
    if not courses:
        return

    try:
        pick = int(input("\n  Enter number to edit: ").strip())
        if pick < 1 or pick > len(courses):
            print("  Invalid choice.")
            return
    except ValueError:
        print("  Please enter a number.")
        return

    course_id, old_name = courses[pick - 1]
    new_name = input(f"  New name for \"{old_name}\": ").strip()
    if not new_name:
        print("  Name cannot be empty. Edit cancelled.")
        return

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE navigator_courses SET course_name = ? WHERE id = ? AND student_id = ?",
        (new_name, course_id, student_id)
    )
    conn.commit()
    conn.close()
    print(f"  Updated: \"{old_name}\" → \"{new_name}\"")


def delete_course(student_id):
    """Lets the Navigator remove one of their courses."""
    courses = view_my_courses(student_id)
    if not courses:
        return

    try:
        pick = int(input("\n  Enter number to delete: ").strip())
        if pick < 1 or pick > len(courses):
            print("  Invalid choice.")
            return
    except ValueError:
        print("  Please enter a number.")
        return

    course_id, name = courses[pick - 1]
    confirm = input(f"  Delete \"{name}\"? (y/n): ").strip().lower()
    if confirm != "y":
        print("  Deletion cancelled.")
        return

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "DELETE FROM navigator_courses WHERE id = ? AND student_id = ?",
        (course_id, student_id)
    )
    conn.commit()
    conn.close()
    print(f"  Deleted: \"{name}\"")

def view_my_pathfinders(student_id):
    """
    Queries the matches table to find all active matches for this Navigator.
    Retrieves and displays the matched Pathfinder's details from the students table.
    """
    print("\n--- Your Assigned Pathfinders ---")
    
    conn = get_connection()
    cursor = conn.cursor()
    
    # SQL Query: Find matches for this navigator, JOIN with students to get Pathfinder details
    # We join matches.pathfinder_id to students.id to read the student's name and email
    query = """
        SELECT students.name, students.email, matches.course_name, matches.timestamp
        FROM matches
        JOIN students ON matches.pathfinder_id = students.id
        WHERE matches.navigator_id = ? AND matches.status = 'active'
    """
    
    try:
        cursor.execute(query, (student_id,))
        active_matches = cursor.fetchall()
        
        if not active_matches:
            print("You do not have any active Pathfinder matches at the moment.")
            return
            
        # Displays the results in a numbered list
        print(f"{'No.':<4} {'Pathfinder Name':<20} {'Email':<30} {'Course':<25}")
        print("-" * 80)
        
        for index, row in enumerate(active_matches, start=1):
            pf_name, pf_email, course_name, timestamp = row
            print(f"{index:<4} {pf_name:<20} {pf_email:<30} {course_name:<25}")
            
    except sqlite3.Error as e:
        print(f"Database error retrieving pathfinders: {e}")