def register_student(self):
    print("\n--- STUDENT REGISTRATION ---")

    # Ask for name and email
    full_name = input("Enter your full name: ").strip()
    email = input("Enter your ALU email: ").strip()

     
    # Check that required fields are not empty
    if not full_name or not email:
        print("Error: Name and email are required.")
        return None

    # Check that the email is an ALCHE email
    if "@" not in email or not email.endswith("alueducation.com"):
        print("Error: Email must contain @ and end with alueducation.com.")
        return None
    
    # Ask for gender
    print("\nChoose your gender:")
    print("1. Male")
    print("2. Female")
    print("3. Other")
    gender_choice = input("Enter gender number: ").strip()

    if gender_choice == "1":
        gender = "Male"
    elif gender_choice == "2":
        gender = "Female"
    elif gender_choice == "3":
        gender = "Other"
    else:
        print("Error: Invalid gender choice.")
        return None
    
    # Check gender is not empty
    if not gender:
        print("Error: Gender is required.")
        return None


    # Show degree choices
    print("\nChoose your degree:")
    print("1. Software Engineering")
    print("2. Entrepreneurial Leadership")
    print("3. International Business and Trade")
    print("4. Global Challenges")

    degree_choice = input("Enter degree number: ").strip()

    # Match the number to the degree name
    if degree_choice == "1":
        degree = "Software Engineering"
    elif degree_choice == "2":
        degree = "Entrepreneurial Leadership"
    elif degree_choice == "3":
        degree = "International Business and Trade"
    elif degree_choice == "4":
        degree = "Global Challenges"
    else:
        print("Error: Invalid degree choice.")
        return None

    # Ask for intake details
    intake_month = input("Enter intake month (Feb/Oct): ").strip().capitalize()
    intake_year = input("Enter intake year: ").strip()
  

    # Validate intake month
    if intake_month != "Feb" and intake_month != "Oct":
        print("Error: Intake month must be Feb or Oct.")
        return None

    # Validate intake year
    if not intake_year.isdigit():
        print("Error: Intake year must be a number.")
        return None


    # Show role choices
    print("\nChoose your role:")
    print("1. Student")
    print("2. Navigator")
    print("3. Both")

    role_choice = input("Enter role number: ").strip()

    # Match the number to the role name
    if role_choice == "1":
        role = "Student"
    elif role_choice == "2":
        role = "Navigator"
    elif role_choice == "3":
        role = "Both"
    else:
        print("Error: Invalid role choice.")
        return None

    # Only navigators need a capacity
    capacity = None

    if role == "Navigator" or role == "Both":
        capacity = input("Enter navigator capacity: ").strip()

        if not capacity.isdigit():
            print("Error: Capacity must be a number.")
            return None

        capacity = int(capacity)
 #Save the student into the database
    cursor = self.connection.cursor()

    cursor.execute("""
        INSERT INTO students (
            full_name,
            email,
            degree,
            intake_month,
            intake_year,
            gender,
            role,
            capacity
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        full_name,
        email,
        gender,
        degree,
        intake_month,
        int(intake_year),
        role,
        capacity
    ))

    # Save changes permanently
    self.connection.commit()

    # Get the new student's ID
    student_id = cursor.lastrowid

    print(f"Student registered successfully. Student ID: {student_id}")

    return student_id

  
   

def login(self):
    print("\n--- LOGIN ---")

    # Ask the user to enter their email
    email = input("Enter your ALCHE email: ").strip()

    # Check that the email was not left empty
    if not email:
        print("Error: Email is required.")
        return None

    # Search the students table for this email
    cursor = self.connection.cursor()

    cursor.execute("""
        SELECT id, full_name, email, degree, intake_month, intake_year, gender, role, capacity
        FROM students
        WHERE email = ?
    """, (email,))

    student_data = cursor.fetchone()

    # If no student was found, login fails
    if student_data is None:
        print("Error: No student found with that email.")
        return None

    # Create a Student object using the data from the database
    student = Student(
        student_data[0],  # id
        student_data[1],  # full_name
        student_data[2],  # email
        student_data[3],  # degree
        student_data[4],  # intake_month
        student_data[5],  # intake_year
        student_data[6],  # gender
        student_data[7],  # role
        student_data[8]   # capacity
    )

    print(f"Login successful. Welcome, {student_data[1]}!")

    return student