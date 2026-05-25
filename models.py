# =============================================================
# models.py — The Compass
# Defines the Student and Match classes.
# These are the objects that carry data around the app
# instead of raw tuples or loose variables.
# Owner: Edith Amondi
# Branch: feature/models-and-auth
# =============================================================


class Student:
    # -------------------------------------------------------
    # Represents one registered ALCHE student on The Compass.
    # Every student retrieved from the database becomes a
    # Student object so data is accessible by name.
    #
    # Usage:
    #   s = Student(id, name, email, degree,
    #               intake_month, intake_year,
    #               gender, role, capacity)
    #
    #   s.name         → "Amara Diallo"
    #   s.role         → "Both"
    #   s.intake_month → "October"
    # -------------------------------------------------------

    def __init__(self, id, name, email, degree,
                 intake_month, intake_year,
                 gender, role, capacity):
        self.id           = id
        self.name         = name
        self.email        = email
        self.degree       = degree
        self.intake_month = intake_month
        self.intake_year  = intake_year
        self.gender       = gender
        self.role         = role
        self.capacity     = capacity

    def __str__(self):
        # -------------------------------------------------------
        # Returns a readable string when you print a Student.
        # Useful for debugging during development.
        # -------------------------------------------------------
        return (
            f"[ID:{self.id}] {self.name} | "
            f"{self.degree} | "
            f"{self.intake_month} {self.intake_year} | "
            f"{self.role}"
        )


class Match:
    # -------------------------------------------------------
    # Represents one connection between a Pathfinder
    # and a Navigator in the matches table.
    #
    # Usage:
    #   m = Match(id, pathfinder_id, navigator_id,
    #             course_name, timestamp, status)
    #
    #   m.course_name → "Enterprise Web Development"
    #   m.status      → "active"
    # -------------------------------------------------------

    def __init__(self, id, pathfinder_id, navigator_id,
                 course_name, timestamp, status):
        self.id            = id
        self.pathfinder_id = pathfinder_id
        self.navigator_id  = navigator_id
        self.course_name   = course_name
        self.timestamp     = timestamp
        self.status        = status

    def __str__(self):
        return (
            f"Match #{self.id} | "
            f"Course: {self.course_name} | "
            f"Status: {self.status} | "
            f"Date: {self.timestamp}"
        )