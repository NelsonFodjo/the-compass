# =============================================================
# utils.py — The Compass
# Shared helper functions used across all other files.
# Owner: Leatitia Mizero
# Branch: feature/database-and-utils
#
# Rule: if a function is needed in more than one file,
# it lives here. Never copy-paste it into multiple files.
# =============================================================

import os
import platform
from colorama import init, Fore, Back, Style

# -------------------------------------------------------
# Initialize colorama.
# autoreset=True means after every print the color resets
# automatically — you don't have to manually reset each time.
# -------------------------------------------------------
init(autoreset=True)


# ── COLOR SHORTCUTS ────────────────────────────────────────
# Use these constants everywhere instead of typing
# Fore.GREEN each time. Makes the code easier to read.

TEAL    = Fore.CYAN + Style.BRIGHT       # Navigator labels, success
GOLD    = Fore.YELLOW + Style.BRIGHT     # Platform name, highlights
WHITE   = Fore.WHITE + Style.BRIGHT      # Normal text
DIM     = Fore.WHITE + Style.DIM         # Muted / secondary text
RED     = Fore.RED + Style.BRIGHT        # Errors, no-match messages
GREEN   = Fore.GREEN + Style.BRIGHT      # Success messages
PURPLE  = Fore.MAGENTA + Style.BRIGHT    # Pathfinder labels
RESET   = Style.RESET_ALL                # Back to terminal default


def clear_screen():
    # -------------------------------------------------------
    # Clears the terminal so each screen feels fresh.
    # Detects the operating system automatically:
    #   Windows → runs 'cls'
    #   Mac / Linux → runs 'clear'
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
    # Uses GOLD for the title and DIM for the tagline.
    # -------------------------------------------------------
    print()
    print(GOLD  + "  ╔══════════════════════════════════════════════╗")
    print(GOLD  + "  ║                                              ║")
    print(GOLD  + "  ║        T H E   C O M P A S S                ║")
    print(WHITE + "  ║     ALCHE Peer Guidance Platform             ║")
    print(DIM   + "  ║  Navigators give direction.                  ║")
    print(DIM   + "  ║  Pathfinders find their way.                 ║")
    print(GOLD  + "  ║                                              ║")
    print(GOLD  + "  ╚══════════════════════════════════════════════╝")
    print()


def print_divider():
    # -------------------------------------------------------
    # Prints a teal divider line to separate sections.
    # Use between the header and menu options,
    # and between sections of a screen.
    # -------------------------------------------------------
    print(TEAL + "  ────────────────────────────────────────────────")


def print_success(message):
    # -------------------------------------------------------
    # Prints a green success message.
    # Use after something worked — registration, match logged, etc.
    # Example: print_success("Match recorded successfully!")
    # -------------------------------------------------------
    print(GREEN + f"  ✔  {message}")


def print_error(message):
    # -------------------------------------------------------
    # Prints a red error message.
    # Use when something goes wrong — invalid input, not found, etc.
    # Example: print_error("Email not found. Please register first.")
    # -------------------------------------------------------
    print(RED + f"  ✘  {message}")


def print_info(message):
    # -------------------------------------------------------
    # Prints a dimmed informational line.
    # Use for secondary details — cohort, degree, email shown
    # under a Navigator's name in search results.
    # Example: print_info("Degree: BSc Software Engineering")
    # -------------------------------------------------------
    print(DIM + f"     {message}")


def print_label(label, value):
    # -------------------------------------------------------
    # Prints a label and value pair on the same line.
    # Label is teal, value is white.
    # Use in profile displays and match result cards.
    # Example: print_label("Name", "Kwame Asante")
    #   prints →   Name   : Kwame Asante
    # -------------------------------------------------------
    print(TEAL + f"  {label:<12}" + WHITE + f": {value}")


def print_section(title):
    # -------------------------------------------------------
    # Prints a section heading inside a screen.
    # Use to separate sub-sections like
    # "As a Pathfinder" and "As a Navigator" in view_matches.
    # -------------------------------------------------------
    print()
    print(GOLD + f"  {title}")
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
    if not email.endswith("alueducation.com"):
        return False
    parts = email.split("@")
    if len(parts) != 2 or len(parts[0]) == 0:
        return False
    return True


def validate_number(value, min_val, max_val):
    # -------------------------------------------------------
    # Checks that a string input can be converted to an integer
    # and falls within the allowed range (min_val to max_val inclusive).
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
    # Keeps asking the user for a number until they give a valid one.
    # Combines input() and validate_number() in one convenient call.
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