"""
Program 1: Interactive CLI Task Manager
Tasks are stored in memory for the duration of the application.
"""

CATEGORIES = ("Work", "Study", "Personal", "Other")
STATUSES = ("Pending", "Completed")


def validate_title(title):
    """Return True when a task title contains non-whitespace text."""
    return bool(title and title.strip())


def validate_description(description):
    """Return True when a description contains non-whitespace text."""
    return bool(description and description.strip())


def add_task(tasks, title, description, category):
    """Add a validated task and return it; raise ValueError for invalid data."""
    if not validate_title(title):
        raise ValueError("Task title cannot be empty.")
    if not validate_description(description):
        raise ValueError("Task description cannot be empty.")
    category = category.strip().title() if category else ""
    if category not in CATEGORIES:
        raise ValueError(f"Invalid category. Choose from: {', '.join(CATEGORIES)}.")
    task = {
        "id": max((item["id"] for item in tasks), default=0) + 1,
        "title": title.strip(),
        "description": description.strip(),
        "category": category,
        "status": "Pending",
    }
    tasks.append(task)
    return task


def search_tasks(tasks, keyword):
    """Find tasks whose title or description contains the keyword."""
    keyword = keyword.strip().casefold()
    if not keyword:
        return []
    return [
        task for task in tasks
        if keyword in task["title"].casefold()
        or keyword in task["description"].casefold()
    ]


def update_task_status(tasks, task_id, status):
    """Update a task's status. Return False if ID or status is invalid."""
    normalized = status.strip().title() if status else ""
    if normalized not in STATUSES:
        return False
    for task in tasks:
        if task["id"] == task_id:
            task["status"] = normalized
            return True
    return False


def delete_task(tasks, task_id):
    """Delete a task by ID. Return True when a task was deleted."""
    for index, task in enumerate(tasks):
        if task["id"] == task_id:
            del tasks[index]
            return True
    return False


def display_tasks(tasks):
    """Print all tasks, or a clear message when no tasks exist."""
    if not tasks:
        print("No tasks found.")
        return
    print("\n--- Task List ---")
    for task in tasks:
        print(
            f'ID: {task["id"]} | Title: {task["title"]} | '
            f'Category: {task["category"]} | Status: {task["status"]}'
        )
        print(f'  Description: {task["description"]}')
    print(f"Total tasks: {len(tasks)}")


def show_menu():
    print("\n========== CLI TASK MANAGER ==========")
    print("1. Add task")
    print("2. View all tasks")
    print("3. Search tasks")
    print("4. Update task status")
    print("5. Delete task")
    print("6. Show task counts")
    print("7. Exit")


def main():
    tasks = []
    while True:
        show_menu()
        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            title = input("Enter task title: ")
            description = input("Enter task description: ")
            category = input(f"Enter category {CATEGORIES}: ")
            try:
                task = add_task(tasks, title, description, category)
                print(f'Task "{task["title"]}" added successfully (ID: {task["id"]}).')
            except ValueError as error:
                print(f"Error: {error}")

        elif choice == "2":
            display_tasks(tasks)

        elif choice == "3":
            keyword = input("Enter title/description keyword: ")
            matches = search_tasks(tasks, keyword)
            if matches:
                display_tasks(matches)
            else:
                print("No matching tasks found.")

        elif choice == "4":
            try:
                task_id = int(input("Enter task ID: "))
                status = input("Enter new status (Pending/Completed): ")
                if update_task_status(tasks, task_id, status):
                    print("Task status updated successfully.")
                else:
                    print("Task ID or status is invalid.")
            except ValueError:
                print("Error: Task ID must be a valid number.")

        elif choice == "5":
            try:
                task_id = int(input("Enter task ID to delete: "))
                if delete_task(tasks, task_id):
                    print("Task deleted successfully.")
                else:
                    print("Task ID not found.")
            except ValueError:
                print("Error: Task ID must be a valid number.")

        elif choice == "6":
            completed = sum(task["status"] == "Completed" for task in tasks)
            pending = sum(task["status"] == "Pending" for task in tasks)
            print(f"Total: {len(tasks)} | Completed: {completed} | Pending: {pending}")

        elif choice == "7":
            print("Thank you for using the CLI Task Manager. Goodbye!")
            break

        else:
            print("Invalid menu option. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
