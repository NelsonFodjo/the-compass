# =============================================================
# main.py — The Compass
# Entry point for the application.
# This file imports functions from all other files and drives
# the app through a while loop and numbered menus.
# No database queries here. No business logic here.
# Only: show menus, read input, call the right function.
# Owner: Nelson Fodjo
# Branch: feature/main-and-readme
# =============================================================

from database import create_tables
from auth import register_student, login
from navigator import add_courses, view_my_pathfinders
from pathfinder import search_navigators, display_results, log_match, view_my_navigators
from utils import (
    clear_screen, print_header, print_divider,
    print_success, print_error, print_info,
    print_label, print_section, get_valid_input,
    GOLD, WHITE, TEAL, DIM, RED, GREEN, PURPLE, RESET
)


# =============================================================
# WELCOME MENU
# =============================================================

def welcome_menu():
    # -------------------------------------------------------
    # Shows the welcome screen with three options.
    # Returns the user's choice as a string.
    # Called every time someone reaches the start of the app.
    # -------------------------------------------------------
    clear_screen()
    print_header()
    print_divider()
    print(TEAL + "  [1] " + WHITE + "Register")
    print(TEAL + "  [2] " + WHITE + "Login")
    print(TEAL + "  [3] " + WHITE + "Exit")
    print_divider()
    choice = input(GOLD + "  Enter choice (1-3): " + RESET).strip()
    return choice


# =============================================================
# MAIN MENU (shown after login)
# =============================================================

def main_menu(student):
    # -------------------------------------------------------
    # Shows the main menu after a student logs in.
    # student is a Student object from models.py
    # Options shown depend on the student's role:
    #   Navigator → sees option 2 only
    #   Pathfinder → sees option 1 only
    #   Both → sees options 1 and 2
    # Returns the user's choice as a string.
    # -------------------------------------------------------
    clear_screen()
    print_header()
    print_divider()
    print_label("Name", student.name)
    print_label("Degree", student.degree)
    print_label("Cohort", f"{student.intake_month} {student.intake_year}")
    print_label("Role", student.role)
    print_divider()

    # Show Find a Navigator only if Pathfinder or Both
    if student.role in ["Pathfinder", "Both"]:
        print(TEAL + "  [1] " + WHITE + "Find a Navigator")

    # Show Add courses only if Navigator or Both
    if student.role in ["Navigator", "Both"]:
        print(TEAL + "  [2] " + WHITE + "Add courses I can guide")

    print(TEAL + "  [3] " + WHITE + "View my matches")
    print(TEAL + "  [4] " + WHITE + "Logout")
    print_divider()
    choice = input(GOLD + "  Enter choice: " + RESET).strip()
    return choice


# =============================================================
# SCREEN HANDLERS
# Each function handles one complete screen and its flow.
# =============================================================

def handle_find_navigator(student):
    # -------------------------------------------------------
    # Full flow for a Pathfinder searching for a Navigator.
    # Step 1: Ask for the course name
    # Step 2: Search the database via search_navigators()
    # Step 3: If results found, display them via display_results()
    # Step 4: Ask the Pathfinder to pick one by number
    # Step 5: Log the match via log_match()
    # Step 6: If no results, show the no-match message
    # -------------------------------------------------------
    clear_screen()
    print_header()
    print_section("FIND A NAVIGATOR")

    course = input(GOLD + "  Enter the course you need help with: " + RESET).strip()

    if not course:
        print_error("Course name cannot be empty.")
        input(DIM + "  Press Enter to go back." + RESET)
        return

    # Search the database for matching Navigators
    results = search_navigators(course)

    if not results:
        print_divider()
        print_error(f'No Navigators are currently available for "{course}".')
        print_info("Please try a different course name or check back later.")
        print_divider()
        input(DIM + "  Press Enter to return to the main menu." + RESET)
        return

    # Display the results
    display_results(results)
    print_divider()

    # Ask the Pathfinder to pick one
    try:
        pick = int(input(GOLD + f"  Select a Navigator (1-{len(results)}): " + RESET).strip())
        if pick < 1 or pick > len(results):
            print_error("Invalid choice.")
            input(DIM + "  Press Enter to go back." + RESET)
            return
    except ValueError:
        print_error("Please enter a number.")
        input(DIM + "  Press Enter to go back." + RESET)
        return

    # The selected Navigator — index is pick minus 1
    selected_navigator = results[pick - 1]

    # Log the match and display the Navigator's contact info
    log_match(student.id, selected_navigator.id, course)

    input(DIM + "\n  Press Enter to return to the main menu." + RESET)


def handle_add_courses(student):
    # -------------------------------------------------------
    # Handles the flow when a Navigator adds courses.
    # Just calls add_courses() from navigator.py.
    # The loop and saving logic lives in navigator.py.
    # -------------------------------------------------------
    clear_screen()
    print_header()
    print_section("ADD COURSES YOU CAN GUIDE")
    add_courses(student.id)
    input(DIM + "\n  Press Enter to return to the main menu." + RESET)


def handle_view_matches(student):
    # -------------------------------------------------------
    # Shows the student's current matches.
    # If Pathfinder or Both → shows Navigators guiding them
    # If Navigator or Both → shows Pathfinders they are guiding
    # Both sections show if role is Both.
    # -------------------------------------------------------
    clear_screen()
    print_header()
    print_section("MY MATCHES")

    if student.role in ["Pathfinder", "Both"]:
        print(WHITE + "  Navigators currently guiding you:\n")
        view_my_navigators(student.id)

    if student.role in ["Navigator", "Both"]:
        print(WHITE + "\n  Pathfinders you are currently guiding:\n")
        view_my_pathfinders(student.id)

    print_divider()
    input(DIM + "  Press Enter to return to the main menu." + RESET)


def handle_logout(student):
    # -------------------------------------------------------
    # Clears the screen and shows a goodbye message.
    # Called when the user picks [4] Logout from the main menu.
    # After this, the outer loop brings them back to the welcome screen.
    # -------------------------------------------------------
    clear_screen()
    print_header()
    print_divider()
    print_success(f"Goodbye, {student.name}. See you on The Compass.")
    print_divider()
    input(DIM + "\n  Press Enter to continue." + RESET)


def handle_exit():
    # -------------------------------------------------------
    # Clears the screen and shows a farewell message.
    # Called when the user picks [3] Exit from the welcome menu.
    # After this, the while loop breaks and the app closes.
    # -------------------------------------------------------
    clear_screen()
    print_header()
    print_divider()
    print(GOLD + "  Thank you for using The Compass.")
    print(DIM   + "  Navigators give direction. Pathfinders find their way.")
    print_divider()
    print()


# =============================================================
# RUN — the main engine
# =============================================================

def run():
    # -------------------------------------------------------
    # Drives the entire application.
    # 1. Creates the database tables on first run
    # 2. Outer loop: welcome screen
    # 3. Inner loop: main menu while logged in
    # -------------------------------------------------------

    # Create the three tables if they do not exist yet
    # Safe to call every time — uses IF NOT EXISTS in SQL
    create_tables()

    # Outer loop — keeps the app alive until the user exits
    while True:
        choice = welcome_menu()

        # ── REGISTER ───────────────────────────────────────
        if choice == "1":
            new_id = register_student()

            if new_id:
                # Log in automatically right after registering
                # Pass the new ID so login() skips the email prompt
                student = login(auto_id=new_id)

                if student and student.role in ["Navigator", "Both"]:
                    # If they registered as a Navigator, immediately
                    # ask them to add their courses
                    handle_add_courses(student)

                print_success("Registration complete. Please log in to continue.")
                input(DIM + "  Press Enter to continue." + RESET)

        # ── LOGIN ──────────────────────────────────────────
        elif choice == "2":
            student = login()

            if student is None:
                # Login failed — go back to welcome screen
                input(DIM + "  Press Enter to try again." + RESET)
                continue

            # Inner loop — keeps the student in the menu until logout
            while True:
                menu_choice = main_menu(student)

                if menu_choice == "1" and student.role in ["Pathfinder", "Both"]:
                    handle_find_navigator(student)

                elif menu_choice == "2" and student.role in ["Navigator", "Both"]:
                    handle_add_courses(student)

                elif menu_choice == "3":
                    handle_view_matches(student)

                elif menu_choice == "4":
                    handle_logout(student)
                    break  # Break inner loop → back to welcome screen

                else:
                    print_error("Invalid choice. Please try again.")
                    input(DIM + "  Press Enter to continue." + RESET)

        # ── EXIT ───────────────────────────────────────────
        elif choice == "3":
            handle_exit()
            break  # Break outer loop → app closes

        else:
            print_error("Invalid choice. Please enter 1, 2, or 3.")
            input(DIM + "  Press Enter to try again." + RESET)


# =============================================================
# ENTRY POINT
# Only runs if this file is executed directly.
# Never runs if this file is imported by another file.
# =============================================================

if __name__ == "__main__":
    run()