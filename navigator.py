import sqlite3
# Import the connection helper from database.py to get a connection to the SQLite database
from database import get_connection 


def add_courses(student_id):
    """
    Runs a loop that keeps asking the Navigator to type a course name.
    Saves each course to the navigator_courses table.
    """
    # --- Brief-Required Comments & Logic ---
    # Tell the user: type a course name and press Enter.
    # Press Enter alone to stop.
    print("\n--- Add Courses You Can Guide ---")
    print("Type a course name and press Enter.")
    print("Press Enter alone (blank line) when you are finished.")
    
    # Start a while True loop to keep asking for course input until the user presses Enter without typing anything
    total_courses_added = 0
    conn = get_connection()
    cursor = conn.cursor()
    
    while True:
        # Inside the loop: ask for course input
        course_input = input("\nEnter course name: ").strip()
        
        # If the input is empty (just Enter pressed), break out of the loop
        if not course_input:
            break
            
        # Otherwise: INSERT one row into navigator_courses (student_id, course_name)
        try:
            cursor.execute(
                "INSERT INTO navigator_courses (student_id, course_name) VALUES (?, ?)",
                (student_id, course_input)
            )
            conn.commit()
            
            # Print confirmation: 'Course added: [course name]'
            print(f"Course added: {course_input}")
            total_courses_added += 1
            
        except sqlite3.Error as e:
            print(f"Database error adding course: {e}")
            
    # After the loop: print how many courses were added total
    print(f"\nFinished! Total courses added: {total_courses_added}")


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