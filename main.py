# =============================================================
# main.py — The Compass
# Entry point for the application.
# This file imports functions from all other files and drives
# the app through a while loop and numbered menus.
# No database queries here. No business logic here.
# Only: show menus, read input, call the right function.
# =============================================================

import os
from database import create_tables
from auth import register_student, login
from navigator import add_courses, view_my_pathfinders, view_my_courses, edit_course, delete_course
from pathfinder import search_navigators, display_results, log_match, view_my_navigators, list_all_courses
from utils import print_header, print_divider, clear_screen


def welcome_menu():
    # -------------------------------------------------------
    # Shows the welcome screen.
    # Called every time the user reaches the start of the app.
    # Returns the user's choice as a string ("1", "2", or "3")
    # -------------------------------------------------------
    clear_screen()
    print_header()
    print_divider()
    print("  [1] Register")
    print("  [2] Login")
    print("  [3] Exit")
    print_divider()
    choice = input("  Enter choice (1-3): ").strip()
    return choice


def main_menu(student):
    # -------------------------------------------------------
    # Shows the main menu after a student logs in.
    # student is a Student object from models.py
    # Displays different options based on the student's role.
    # Returns the user's choice as a string.
    # -------------------------------------------------------
    clear_screen()
    print_header()
    print_divider()
    print(f"  Welcome, {student.name}")
    print(f"  {student.degree}  |  {student.intake_month} {student.intake_year}")
    print(f"  Role: {student.role}")
    print_divider()

    # Show Find a Navigator only if the student is a Pathfinder or Both
    if student.role in ["Pathfinder", "Both"]:
        print("  [1] Find a Navigator")

    # Show course options only if the student is a Navigator or Both
    if student.role in ["Navigator", "Both"]:
        print("  [2] Add courses I can guide")
        print("  [5] Manage my courses")

    print("  [3] View my matches")
    print("  [4] Logout")
    print_divider()
    choice = input("  Enter choice: ").strip()
    return choice


def handle_find_navigator(student):
    clear_screen()
    print_header()
    print_divider()
    print("  FIND A NAVIGATOR")
    print_divider()

    # Step 1: Show all available courses and let the Pathfinder pick by number
    courses = list_all_courses()

    if not courses:
        print("  No courses are currently available. Check back later.")
        input("  Press Enter to return to the main menu.")
        return

    print("  Available courses:\n")
    for i, name in enumerate(courses, start=1):
        print(f"  [{i}] {name}")
    print_divider()

    try:
        pick = int(input(f"  Select a course (1-{len(courses)}): ").strip())
        if pick < 1 or pick > len(courses):
            print("  Invalid choice.")
            input("  Press Enter to go back.")
            return
    except ValueError:
        print("  Please enter a number.")
        input("  Press Enter to go back.")
        return

    course = courses[pick - 1]

    # Step 2: Search for Navigators who teach that course
    results = search_navigators(course)

    if not results:
        print_divider()
        print(f'  No Navigators are currently available for "{course}".')
        print("  Please check back later.")
        print_divider()
        input("  Press Enter to return to the main menu.")
        return

    # Step 3: Show the Navigators and let the Pathfinder pick one
    display_results(results)
    print_divider()

    try:
        pick = int(input(f"  Select a Navigator (1-{len(results)}): ").strip())
        if pick < 1 or pick > len(results):
            print("  Invalid choice.")
            input("  Press Enter to go back.")
            return
    except ValueError:
        print("  Please enter a number.")
        input("  Press Enter to go back.")
        return

    selected_navigator = results[pick - 1]
    log_match(student.id, selected_navigator.id, course)

    input("  Press Enter to return to the main menu.")


def handle_add_courses(student):
    # -------------------------------------------------------
    # Handles the flow when a Navigator adds courses.
    # Calls add_courses() from navigator.py
    # -------------------------------------------------------
    clear_screen()
    print_header()
    print_divider()
    print("  ADD COURSES YOU CAN GUIDE")
    print_divider()
    add_courses(student.id)
    input("\n  Press Enter to return to the main menu.")


def handle_manage_courses(student):
    while True:
        clear_screen()
        print_header()
        print_divider()
        print("  MANAGE MY COURSES")
        print_divider()
        view_my_courses(student.id)
        print_divider()
        print("  [1] Add a course")
        print("  [2] Edit a course")
        print("  [3] Delete a course")
        print("  [4] Back to main menu")
        print_divider()
        choice = input("  Enter choice (1-4): ").strip()

        if choice == "1":
            add_courses(student.id)
            input("\n  Press Enter to continue.")
        elif choice == "2":
            edit_course(student.id)
            input("\n  Press Enter to continue.")
        elif choice == "3":
            delete_course(student.id)
            input("\n  Press Enter to continue.")
        elif choice == "4":
            break
        else:
            input("  Invalid choice. Press Enter to try again.")


def handle_view_matches(student):
    # -------------------------------------------------------
    # Handles viewing matches depending on the student's role.
    # If Pathfinder or Both — shows Navigators guiding them
    # If Navigator or Both — shows Pathfinders they are guiding
    # -------------------------------------------------------
    clear_screen()
    print_header()
    print_divider()
    print("  MY MATCHES")
    print_divider()

    if student.role in ["Pathfinder", "Both"]:
        print("  Navigators currently guiding you:\n")
        view_my_navigators(student.id)

    if student.role in ["Navigator", "Both"]:
        print("\n  Pathfinders you are currently guiding:\n")
        view_my_pathfinders(student.id)

    print_divider()
    input("  Press Enter to return to the main menu.")


def run():
    # -------------------------------------------------------
    # The main function that drives the entire app.
    # Creates the database tables on first run.
    # Outer loop: welcome screen (register / login / exit)
    # Inner loop: main menu (actions while logged in)
    # -------------------------------------------------------

    # Create the three tables if they do not exist yet
    create_tables()

    # Outer loop — keeps the app running until the user exits
    while True:
        choice = welcome_menu()

        if choice == "1":
            # -----------------------------------------------
            # Register a new student
            # register_student() returns the new student's ID
            # After registering, if they are a Navigator or Both,
            # immediately ask them to add their courses
            # -----------------------------------------------
            new_id = register_student()
            if new_id:
                # Log in automatically after registration
                student = login(auto_id=new_id)
                if student and student.role in ["Navigator", "Both"]:
                    handle_add_courses(student)
                print("\n  Registration complete. Please log in to continue.")
                input("  Press Enter to continue.")

        elif choice == "2":
            # -----------------------------------------------
            # Log in an existing student
            # login() returns a Student object or None
            # If login succeeds, enter the inner menu loop
            # -----------------------------------------------
            student = login()

            if student is None:
                # Login failed — go back to welcome screen
                input("  Press Enter to try again.")
                continue

            # Inner loop — keeps the student in the main menu until logout
            while True:
                menu_choice = main_menu(student)

                if menu_choice == "1" and student.role in ["Pathfinder", "Both"]:
                    handle_find_navigator(student)

                elif menu_choice == "2" and student.role in ["Navigator", "Both"]:
                    handle_add_courses(student)

                elif menu_choice == "5" and student.role in ["Navigator", "Both"]:
                    handle_manage_courses(student)

                elif menu_choice == "3":
                    handle_view_matches(student)

                elif menu_choice == "4":
                    # Logout — break inner loop, go back to welcome screen
                    clear_screen()
                    print_header()
                    print(f"\n  Goodbye, {student.name}. See you on The Compass.\n")
                    input("  Press Enter to continue.")
                    break

                else:
                    print("  Invalid choice. Please try again.")
                    input("  Press Enter to continue.")

        elif choice == "3":
            # -----------------------------------------------
            # Exit the app entirely
            # -----------------------------------------------
            clear_screen()
            print_header()
            print("\n  Thank you for using The Compass.")
            print("  Navigators give direction. Pathfinders find their way.\n")
            break

        else:
            input("  Invalid choice. Press Enter to try again.")


# -------------------------------------------------------
# Entry point — only runs if this file is executed directly
# Never runs if this file is imported by another file
# -------------------------------------------------------
if __name__ == "__main__":
    run()