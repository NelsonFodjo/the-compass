# =============================================================
# main.py — The Compass
# Entry point. Drives the app through menus and a while loop.
# No database queries here. No business logic here.
# Only: show menus, read input, call the right function.
# Owner: Nelson Fodjo
# Branch: feature/main-and-readme
# =============================================================

from database import create_tables
from auth import register_student, login
from navigator import manage_courses, view_my_pathfinders
from pathfinder import search_navigators, display_results, log_match, view_my_navigators
from utils import (
    clear_screen, print_header, print_divider,
    print_success, print_error, print_info,
    print_label, print_section
)


def welcome_menu():
    # -------------------------------------------------------
    # Shows the welcome screen with three options.
    # Returns the user's raw input as a string.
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
    # Options depend on the student's role:
    #   Navigator  → sees [2] only
    #   Pathfinder → sees [1] only
    #   Both       → sees [1] and [2]
    # Returns the user's raw input as a string.
    # -------------------------------------------------------
    clear_screen()
    print_header()
    print_divider()
    print_label("Name",   student.name)
    print_label("Degree", student.degree)
    print_label("Cohort", f"{student.intake_month} {student.intake_year}")
    print_label("Role",   student.role)
    print_label("Gender", student.gender)
    print_divider()

    if student.role in ["Pathfinder", "Both"]:
        print("  [1] Find a Navigator")

    if student.role in ["Navigator", "Both"]:
        print("  [2] Manage my courses")

    print("  [3] View my matches")
    print("  [4] Logout")
    print_divider()
    choice = input("  Enter choice: ").strip()
    return choice


def handle_find_navigator(student):
    # -------------------------------------------------------
    # Full flow for a Pathfinder searching for a Navigator.
    # Step 1: Ask for the course name
    # Step 2: Call search_navigators()
    # Step 3: If results, call display_results()
    # Step 4: Ask Pathfinder to pick one by number
    # Step 5: Call log_match() to save and show contact info
    # Step 6: If no results, show no-match message
    # -------------------------------------------------------
    clear_screen()
    print_header()
    print_section("FIND A NAVIGATOR")

    course = input("  Enter the course you need help with: ").strip()

    if not course:
        print_error("Course name cannot be empty.")
        input("  Press Enter to go back.")
        return

    results = search_navigators(course)

    if not results:
        print_divider()
        print_error(f'No Navigators are currently available for "{course}".')
        print_info("Please try a different course name or check back later.")
        print_divider()
        input("  Press Enter to return to the main menu.")
        return

    display_results(results)
    print_divider()

    try:
        pick = int(input(f"  Select a Navigator (1-{len(results)}): ").strip())
        if pick < 1 or pick > len(results):
            print_error("Invalid choice.")
            input("  Press Enter to go back.")
            return
    except ValueError:
        print_error("Please enter a number.")
        input("  Press Enter to go back.")
        return

    selected_navigator = results[pick - 1]
    log_match(student.id, selected_navigator.id, course)
    input("\n  Press Enter to return to the main menu.")


def handle_manage_courses(student):
    # -------------------------------------------------------
    # Opens the course management menu for a Navigator.
    # Calls manage_courses() from navigator.py.
    # -------------------------------------------------------
    clear_screen()
    print_header()
    manage_courses(student.id)


def handle_view_matches(student):
    # -------------------------------------------------------
    # Shows the student's current active matches.
    # Pathfinder or Both → shows Navigators guiding them
    # Navigator or Both  → shows Pathfinders they are guiding
    # -------------------------------------------------------
    clear_screen()
    print_header()
    print_section("MY MATCHES")

    if student.role in ["Pathfinder", "Both"]:
        print("  Navigators currently guiding you:\n")
        view_my_navigators(student.id)

    if student.role in ["Navigator", "Both"]:
        print("\n  Pathfinders you are currently guiding:\n")
        view_my_pathfinders(student.id)

    print_divider()
    input("  Press Enter to return to the main menu.")


def handle_logout(student):
    # -------------------------------------------------------
    # Shows a goodbye message then returns to welcome screen.
    # -------------------------------------------------------
    clear_screen()
    print_header()
    print_divider()
    print_success(f"Goodbye, {student.name}. See you on The Compass.")
    print_divider()
    input("\n  Press Enter to continue.")


def handle_exit():
    # -------------------------------------------------------
    # Shows a farewell message then closes the app.
    # -------------------------------------------------------
    clear_screen()
    print_header()
    print_divider()
    print("  Thank you for using The Compass.")
    print("  Navigators give direction. Pathfinders find their way.")
    print_divider()
    print()


def run():
    # -------------------------------------------------------
    # The main engine. Drives the entire app.
    # 1. Creates tables on first run
    # 2. Outer loop: welcome screen
    # 3. Inner loop: main menu while logged in
    # -------------------------------------------------------

    # Create the three tables if they do not exist yet
    create_tables()

    # Outer loop — keeps the app alive until the user exits
    while True:
        choice = welcome_menu()

        if choice == "1":
            # ── Register ────────────────────────────────────
            new_id = register_student()
            if new_id:
                student = login(auto_id=new_id)
                if student and student.role in ["Navigator", "Both"]:
                    handle_manage_courses(student)
                print_success("Registration complete. Please log in to continue.")
                input("  Press Enter to continue.")

        elif choice == "2":
            # ── Login ───────────────────────────────────────
            student = login()
            if student is None:
                input("  Press Enter to try again.")
                continue

            # Inner loop — main menu until logout
            while True:
                menu_choice = main_menu(student)

                if menu_choice == "1" and student.role in ["Pathfinder", "Both"]:
                    handle_find_navigator(student)

                elif menu_choice == "2" and student.role in ["Navigator", "Both"]:
                    handle_manage_courses(student)

                elif menu_choice == "3":
                    handle_view_matches(student)

                elif menu_choice == "4":
                    handle_logout(student)
                    break

                else:
                    print_error("Invalid choice. Please try again.")
                    input("  Press Enter to continue.")

        elif choice == "3":
            # ── Exit ────────────────────────────────────────
            handle_exit()
            break

        else:
            print_error("Invalid choice. Please enter 1, 2, or 3.")
            input("  Press Enter to try again.")


if __name__ == "__main__":
    run()