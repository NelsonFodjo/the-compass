""" This file contains general helper functions used across the whole app.
 Other files will import from here instead of rewriting the same code."""

import os

def print_divider():
    """This function prints a line of 45 dashes that separetes section on screen"""

    print("-" * 45)

def print_header():
    
    """" This function prints The Compass banner
    Call it at the top of every screen so the app looks consistent """
    print_divider()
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
    print_divider()


def clear_screen():
     """ This function clears the terminal screen
      if os.name is window(new technology), os.system() will use 'cls' command to crean screen
        if os.name is linux or mac, os.system() will use 'clear' command to clean screen """
    
if os.name == "nt":
    os.system("cls")   
else:
    os.system("clear") 
        

def validate_email(email):
    """" This function checks if the email is valid
      It must contain @ and must end with alueducation.com
      Returns True if valid, and false if not
      
      urgs: email: the email to be validated"""

    if "@" in email and email.endswith("alueducation.com"):
        return True
    else:
        return False


def get_valid_input(value, min_val, max_val):
    """ this function prompt the user for input and validate two things
    whether is whole number and value lies betwen Max_val or min_value.
      it will keep prompting the suser untill they enter valid input.
      
      urgs: value: the prompt message to be displayed to the user
      urgs: min_val: the minimum value allowed
      Urgs: max_val: the maximum value allowed

      return the valid input from the user """

    while True:
        try:
            num = int(input(value))
            if min_val <= num <= max_val:
                return num
            print(f"Please enter a number between {min_val} and {max_val}.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")

def print_success(message):
    """ Prints success messages


    urgs: message: the message to be printed"""

    print(f"[SUCCESS] {message}")


def print_error(message):
    """ Prints error messages


    urgs: message: the message to be printed"""
    print(f"[ERROR] {message}")


def print_info(message):
    """ Prints general information messages
    urgs: message: the message to be printed"""
    print(f"[INFO] {message}")


def print_label(label, value):
    """ Prints labels with their values
    urgs: label: the label to be printed
    urgs: value: the value to be printed"""
    print(f"{label}: {value}")


def print_section(title):
    """ Prints section headings
    urgs: title: the title of the section"""

    print("")
    print_divider()
    print(title.upper())
    print_divider()
