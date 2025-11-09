# project_management.py
"""Project Management App using the Project class."""

from project import Project

FILENAME = "projects.txt"
MENU = "(L)oad projects\n(S)ave projects\n(D)isplay projects\n(F)ilter projects by date\n(A)dd new project\n(U)pdate project\n(Q)uit"


def main():
    """Main function to run the project management app."""
    projects = load_projects(FILENAME)
    print(MENU)
    choice = input(">>> ").lower()

    while choice != 'q':
        if choice == 'l':
            filename = input("Enter filename to load: ")
            projects = load_projects(filename)
        elif choice == 's':
            filename = input("Enter filename to save: ")
            save_projects(filename, projects)
        elif choice == 'd':
            display_projects(projects)
        elif choice == 'f':
            date_str = input("Show projects that start after date (dd/mm/yyyy): ")
            filter_projects_by_date(projects, date_str)
        elif choice == 'a':
            add_new_project(projects)
        elif choice == 'u':
            update_project(projects)
        else:
            print("Invalid choice")
        print(MENU)
        choice = input(">>> ").lower()

    save_projects(FILENAME, projects)
    print("Goodbye!")


def load_projects(filename):
    """Load projects from file."""
    projects = []
    with open(filename, 'r') as in_file:
        next(in_file)  # skip header
        for line in in_file:
            parts = line.strip().split('\t')
            name, start_date, priority, cost_estimate, completion = parts
            project = Project(name, start_date, priority, cost_estimate, completion)
            projects.append(project)
    return projects


def save_projects(filename, projects):
    """Save projects to file."""
    with open(filename, 'w') as out_file:
        print("Name\tStart Date\tPriority\tCost Estimate\tCompletion Percentage", file=out_file)
        for project in projects:
            print(f"{project.name}\t{project.start_date}\t{project.priority}\t"
                  f"{project.cost_estimate:.2f}\t{project.completion_percentage}", file=out_file)


def display_projects(projects):
    """Display incomplete and completed projects."""
    print("Incomplete projects:")
    for project in sorted([p for p in projects if not p.is_complete()]):
        print(f"  {project}")
    print("Completed projects:")
    for project in sorted([p for p in projects if p.is_complete()]):
        print(f"  {project}")


def filter_projects_by_date(projects, date_str):
    """Filter and show projects that start after a given date."""
    from datetime import datetime
    input_date = datetime.strptime(date_str, "%d/%m/%Y").date()
    filtered = [p for p in projects if datetime.strptime(p.start_date, "%d/%m/%Y").date() >= input_date]
    for project in sorted(filtered, key=lambda p: p.start_date):
        print(project)


def add_new_project(projects):
    """Add a new project."""
    name = input("Name: ")
    start_date = input("Start date (dd/mm/yyyy): ")
    priority = int(input("Priority: "))
    cost_estimate = float(input("Cost estimate: "))
    completion = int(input("Percent complete: "))
    project = Project(name, start_date, priority, cost_estimate, completion)
    projects.append(project)


def update_project(projects):
    """Update an existing project."""
    for i, project in enumerate(projects):
        print(f"{i} {project}")
    choice = int(input("Project choice: "))
    project = projects[choice]
    print(project)
    new_completion = input("New Percentage: ")
    new_priority = input("New Priority: ")
    if new_completion != "":
        project.completion_percentage = int(new_completion)
    if new_priority != "":
        project.priority = int(new_priority)


if __name__ == '__main__':
    main()
