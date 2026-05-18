# =============================================================
# utils.py — The Compass
# Shared helper functions used across all other files.
# Owner: Leatitia Amondi
# Branch: feature/database-and-utils
# =============================================================

import os
import platform


def clear_screen():
    # -------------------------------------------------------
    # Clears the terminal so each screen feels fresh.
    # Detects the operating system automatically:
    #   Windows  → runs 'cls'
    #   Mac/Linux → runs 'clear'
    # Call this at the start of every screen function.
    # -------------------------------------------------------
    if platform.system() == "Windows":
        os.system("cls")
    else:
        os.system("clear")


def print_header():
    # -------------------------------------------------------
    # Prints The Compass banner at the top of every screen.
    # Call this right after clear_screen() on every screen.
    # -------------------------------------------------------
    print()
    print("  ╔══════════════════════════════════════════════╗")
    print("  ║                                              ║")
    print("  ║            T H E   C O M P A S S             ║")
    print("  ║        ALCHE Peer Guidance Platform          ║")
    print("  ║          Navigators give direction.          ║")
    print("  ║          Pathfinders find their way.         ║")
    print("  ║                                              ║")
    print("  ╚══════════════════════════════════════════════╝")
    print()


def print_divider():
    # -------------------------------------------------------
    # Prints a divider line to separate sections.
    # Use between the header and menu options,
    # and between sections of a screen.
    # -------------------------------------------------------
    print("  ------------------------------------------------")


def print_success(message):
    # -------------------------------------------------------
    # Prints a success message with a checkmark.
    # Use after something worked — registration, match logged.
    # Example: print_success("Match recorded successfully!")
    # -------------------------------------------------------
    print(f"  [OK] {message}")


def print_error(message):
    # -------------------------------------------------------
    # Prints an error message with a marker.
    # Use when something goes wrong — invalid input, not found.
    # Example: print_error("Email not found. Please register first.")
    # -------------------------------------------------------
    print(f"  [!] {message}")


def print_info(message):
    # -------------------------------------------------------
    # Prints a secondary informational line.
    # Use for secondary details shown under a main result.
    # Example: print_info("Degree: BSc Software Engineering")
    # -------------------------------------------------------
    print(f"      {message}")


def print_label(label, value):
    # -------------------------------------------------------
    # Prints a label and value pair on the same line.
    # Use in profile displays and match result cards.
    # Example: print_label("Name", "Kwame Asante")
    #   prints →   Name        : Kwame Asante
    # -------------------------------------------------------
    print(f"  {label:<12}: {value}")


def print_section(title):
    # -------------------------------------------------------
    # Prints a section heading inside a screen.
    # Use to separate sub-sections on one screen.
    # Example: print_section("FIND A NAVIGATOR")
    # -------------------------------------------------------
    print()
    print(f"  {title}")
    print_divider()


def validate_email(email):
    # -------------------------------------------------------
    # Checks that an email address is valid for ALCHE.
    # Rules:
    #   1. Must contain exactly one "@" character
    #   2. Must end with "alueducation.com"
    # Returns True if valid, False if not.
    # Used in register_student() inside auth.py.
    # -------------------------------------------------------
    if "@" not in email:
        return False
    if not email.endswith("alustudent.com"):
        return False
    parts = email.split("@")
    if len(parts) != 2 or len(parts[0]) == 0:
        return False
    return True


def validate_number(value, min_val, max_val):
    # -------------------------------------------------------
    # Checks that a string input can be converted to an integer
    # and falls within the allowed range (inclusive).
    # Returns True if valid, False if not.
    # Use for all numbered menu choices and capacity input.
    # Example: validate_number("3", 1, 5) → True
    # Example: validate_number("9", 1, 5) → False
    # Example: validate_number("abc", 1, 5) → False
    # -------------------------------------------------------
    try:
        number = int(value)
        return min_val <= number <= max_val
    except ValueError:
        return False


def get_valid_input(prompt, min_val, max_val):
    # -------------------------------------------------------
    # Keeps asking the user for a number until they give
    # a valid one within the allowed range.
    # Returns the valid integer once the user gets it right.
    # Use this for every numbered menu in the app.
    # Example:
    #   choice = get_valid_input("Select (1-3): ", 1, 3)
    # -------------------------------------------------------
    while True:
        value = input(f"  {prompt}").strip()
        if validate_number(value, min_val, max_val):
            return int(value)
        print_error(f"Please enter a number between {min_val} and {max_val}.")