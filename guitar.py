# guitar.py
"""Guitar class for storing guitar details."""

VINTAGE_AGE = 50


class Guitar:
    """Class to represent a Guitar."""

    def __init__(self, name="", year=0, cost=0.0):
        """Initialise a Guitar instance."""
        self.name = name
        self.year = year
        self.cost = cost

    def get_age(self):
        """Return age of the guitar."""
        from datetime import date
        return date.today().year - self.year

    def is_vintage(self):
        """Return True if guitar is vintage."""
        return self.get_age() >= VINTAGE_AGE

    def __lt__(self, other):
        """Less-than comparison for sorting by year."""
        return self.year < other.year

    def __str__(self):
        """Return string representation of a Guitar."""
        vintage_string = " (vintage)" if self.is_vintage() else ""
        return f"{self.name} ({self.year}) : ${self.cost:,.2f}{vintage_string}"


