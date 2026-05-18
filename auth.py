# =============================================================
# auth.py — The Compass
# Handles student registration and login.
# Owner: Edith Amondi
# Branch: feature/models-and-auth
# =============================================================

from database import get_connection
from models import Student
from utils import (
    print_success, print_error, print_info,
    print_divider, print_label,
    validate_email, validate_number,
    GOLD, WHITE, TEAL, DIM, RESET
)


# ── DEGREE OPTIONS ─────────────────────────────────────────
# Defined once here so both register and display use the same list
DEGREES = [
    "BSc Software Engineering",
    "BSc Computer Science",
    "BSc Entrepreneurial Leadership",
    "BSc International Business and Trade"
]

INTAKE_MONTHS = ["February", "October"]

GENDERS = ["Male", "Female", "Prefer not to say"]

ROLES = ["Navigator", "Pathfinder", "Both"]


def register_student():
    # -------------------------------------------------------
    # Collects all details from a new student and saves them
    # to the students table in the database.
    # Returns the new student's auto-assigned ID on success.
    # Returns None if registration fails for any reason.
    #
    # Step 1:  Ask for name — cannot be empty
    # Step 2:  Ask for email — must be a valid ALCHE email
    #          and must not already exist in the database
    # Step 3:  Show the 4 degrees as a numbered list
    # Step 4:  Ask for intake month — February or October
    # Step 5:  Ask for intake year — must be a 4-digit number
    # Step 6:  Ask for gender — from a numbered list
    # Step 7:  Ask for role — Navigator / Pathfinder / Both
    # Step 8:  If Navigator or Both, ask for capacity (1-5)
    # Step 9:  INSERT all data into the students table
    # Step 10: Return the auto-assigned student ID
    # -------------------------------------------------------

    print(WHITE + "\n  Let's get you registered.\n")

    # ── Step 1: Name ────────────────────────────────────────
    while True:
        name = input(GOLD + "  Full name: " + RESET).strip()
        if name:
            break
        print_error("Name cannot be empty.")

    # ── Step 2: Email ───────────────────────────────────────
    while True:
        email = input(GOLD + "  ALCHE email: " + RESET).strip().lower()
        if not validate_email(email):
            print_error("Please enter a valid ALCHE email (e.g. a.name@alueducation.com).")
            continue
        # Check if email already exists in the database
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id FROM students WHERE email = ?", (email,))
        existing = cursor.fetchone()
        conn.close()
        if existing:
            print_error("This email is already registered. Please login instead.")
            return None
        break

    # ── Step 3: Degree ──────────────────────────────────────
    print(WHITE + "\n  Select your degree:")
    for i, degree in enumerate(DEGREES, start=1):
        print(TEAL + f"    [{i}] " + WHITE + degree)

    while True:
        degree_choice = input(GOLD + "  Select (1-4): " + RESET).strip()
        if validate_number(degree_choice, 1, 4):
            degree = DEGREES[int(degree_choice) - 1]
            break
        print_error("Please enter a number between 1 and 4.")

    # ── Step 4: Intake month ────────────────────────────────
    print(WHITE + "\n  Select your intake month:")
    for i, month in enumerate(INTAKE_MONTHS, start=1):
        print(TEAL + f"    [{i}] " + WHITE + month)

    while True:
        month_choice = input(GOLD + "  Select (1-2): " + RESET).strip()
        if validate_number(month_choice, 1, 2):
            intake_month = INTAKE_MONTHS[int(month_choice) - 1]
            break
        print_error("Please enter 1 or 2.")

    # ── Step 5: Intake year ─────────────────────────────────
    while True:
        intake_year = input(GOLD + "  Intake year (e.g. 2024): " + RESET).strip()
        if intake_year.isdigit() and len(intake_year) == 4:
            intake_year = int(intake_year)
            break
        print_error("Please enter a valid 4-digit year.")

    # ── Step 6: Gender ──────────────────────────────────────
    print(WHITE + "\n  Select your gender:")
    for i, g in enumerate(GENDERS, start=1):
        print(TEAL + f"    [{i}] " + WHITE + g)

    while True:
        gender_choice = input(GOLD + "  Select (1-3): " + RESET).strip()
        if validate_number(gender_choice, 1, 3):
            gender = GENDERS[int(gender_choice) - 1]
            break
        print_error("Please enter a number between 1 and 3.")

    # ── Step 7: Role ────────────────────────────────────────
    print(WHITE + "\n  Select your role:")
    for i, role in enumerate(ROLES, start=1):
        print(TEAL + f"    [{i}] " + WHITE + role)

    while True:
        role_choice = input(GOLD + "  Select (1-3): " + RESET).strip()
        if validate_number(role_choice, 1, 3):
            role = ROLES[int(role_choice) - 1]
            break
        print_error("Please enter a number between 1 and 3.")

    # ── Step 8: Capacity ────────────────────────────────────
    capacity = 0
    if role in ["Navigator", "Both"]:
        print(WHITE + "\n  How many Pathfinders are you willing to guide at once?")
        while True:
            cap = input(GOLD + "  Capacity (1-5): " + RESET).strip()
            if validate_number(cap, 1, 5):
                capacity = int(cap)
                break
            print_error("Please enter a number between 1 and 5.")

    # ── Step 9: Save to database ────────────────────────────
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO students
                (name, email, degree, intake_month, intake_year, gender, role, capacity)
            VALUES
                (?, ?, ?, ?, ?, ?, ?, ?)
        """, (name, email, degree, intake_month, intake_year, gender, role, capacity))
        conn.commit()

        # Step 10: Get the auto-assigned ID
        new_id = cursor.lastrowid
        conn.close()

        print_divider()
        print_success(f"Welcome to The Compass, {name}!")
        print_info(f"Your student ID: ALU-{str(new_id).zfill(5)}")
        print_divider()

        return new_id

    except Exception as e:
        print_error(f"Registration failed: {e}")
        return None


def login(auto_id=None):
    # -------------------------------------------------------
    # Authenticates a student and returns a Student object.
    # If auto_id is provided (right after registration),
    # skips the email prompt and fetches by ID directly.
    # If auto_id is None, asks the user to type their email.
    # Returns a Student object on success, or None on failure.
    # -------------------------------------------------------
    conn = get_connection()
    cursor = conn.cursor()

    if auto_id is not None:
        # ── Auto-login after registration ───────────────────
        cursor.execute("SELECT * FROM students WHERE id = ?", (auto_id,))
    else:
        # ── Manual login via email ──────────────────────────
        print(WHITE + "\n  Welcome back.\n")
        email = input(GOLD + "  Enter your ALCHE email: " + RESET).strip().lower()
        cursor.execute("SELECT * FROM students WHERE email = ?", (email,))

    row = cursor.fetchone()
    conn.close()

    if row is None:
        print_error("No account found. Please register first.")
        return None

    # Build and return a Student object from the database row
    student = Student(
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

    if auto_id is None:
        print_success(f"Welcome back, {student.name}!")

    return student