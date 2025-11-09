# myguitars.py
from guitar import Guitar

FILENAME = "guitars.csv"


def main():
    """Main program for managing guitars."""
    guitars = load_guitars(FILENAME)
    print("These are my guitars:")
    display_guitars(guitars)

    print("\nAdd new guitars:")
    guitars += get_new_guitars()

    print("\nSorted guitars:")
    guitars.sort()
    display_guitars(guitars)

    save_guitars(FILENAME, guitars)


def load_guitars(filename):
    """Load guitars from CSV file."""
    guitars = []
    with open(filename, "r") as in_file:
        for line in in_file:
            name, year, cost = line.strip().split(",")
            guitars.append(Guitar(name, int(year), float(cost)))
    return guitars


def display_guitars(guitars):
    """Display all guitars."""
    for i, guitar in enumerate(guitars, 1):
        print(f"Guitar {i}: {guitar}")


def get_new_guitars():
    """Prompt user to add new guitars."""
    new_guitars = []
    name = input("Name: ")
    while name != "":
        year = int(input("Year: "))
        cost = float(input("Cost: $"))
        new_guitar = Guitar(name, year, cost)
        new_guitars.append(new_guitar)
        print(f"{new_guitar} added.")
        name = input("Name: ")
    return new_guitars


def save_guitars(filename, guitars):
    """Save all guitars to file."""
    with open(filename, "w") as out_file:
        for guitar in guitars:
            print(f"{guitar.name},{guitar.year},{guitar.cost}", file=out_file)


if __name__ == '__main__':
    main()

