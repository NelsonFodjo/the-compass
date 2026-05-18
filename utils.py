# # This file contains small helper functions used across the whole app.
# # Other files will import from here instead of rewriting the same code.

import os


def print_header():
#     # This function prints The Compass banner
#     # Call it at the top of every screen so the app looks consistent
    print("")
    print("         ||THE COMPASS||")
    print("  || ALCHE Peer Guidance Platform ||")
    print(" ||Navigators give direction.||")
    print(" ||Pathfinders find their way.||")
    print("")
    print_divider()


def print_divider():
#     # This function prints a line of dashes
#     # Use it to separate sections on the screen

    print("-" * 45)


def clear_screen():
#     # This function clears the terminal screen
#     # os.name is 'nt'(new technology) on Windows, anything else is Mac or Linux

    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")  # Mac or Linux


def validate_email(email):
#     # This function checks if the email is valid
#     # It must contain @ and must end with alueducation.com
#     # Returns True if valid, False if not

    if "@" in email and email.endswith("alueducation.com"):
        return True
    else:
        return False


def validate_number(value, min_val, max_val):
#     # This function checks if the input is a valid number
#     # It must be a whole number and must be between min_val and max_val
#     # Returns True if valid, False if not

#     # Try to convert the input to a number
#     # If it cannot be converted (e.g. user typed letters), go to except
    try:
        number = int(value)
        if min_val <= number <= max_val:
            return True
        else:
            return False
    except ValueError:
        return False
