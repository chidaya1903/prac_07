# language_file_reader.py
"""Reads languages from a CSV and prints ProgrammingLanguage objects."""

from programming_language import ProgrammingLanguage

FILENAME = "languages.csv"


def main():
    """Read file and display programming languages."""
    languages = []
    with open(FILENAME, "r") as in_file:
        next(in_file)  # Skip header
        for line in in_file:
            parts = line.strip().split(",")
            name = parts[0]
            typing = parts[1]
            reflection = parts[2].lower() == "yes"
            year = int(parts[3])
            pointer_arithmetic = parts[4].lower() == "yes"
            language = ProgrammingLanguage(name, typing, reflection, year, pointer_arithmetic)
            languages.append(language)

    for language in languages:
        print(language)


if __name__ == '__main__':
    main()


