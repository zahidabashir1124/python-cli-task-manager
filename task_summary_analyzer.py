"""
Program 2: Task Summary Analyzer
Collects a set of tasks and reports completion and category statistics.
"""

CATEGORIES = ("Work", "Study", "Personal", "Other")
STATUSES = ("Completed", "Pending")


def collect_tasks(input_func=input, print_func=print):
    """Collect a user-selected number of validated tasks."""
    tasks = []
    while True:
        raw_count = input_func("How many tasks do you want to enter? ")
        try:
            count = int(raw_count)
            if count < 0:
                print_func("Please enter zero or a positive whole number.")
                continue
            break
        except ValueError:
            print_func("Invalid number. Please enter a whole number.")

    for number in range(1, count + 1):
        print_func(f"\nTask {number}")
        while True:
            title = input_func("Task title: ").strip()
            if title:
                break
            print_func("Task title cannot be empty. Try again.")

        while True:
            category = input_func(f"Category {CATEGORIES}: ").strip().title()
            if category in CATEGORIES:
                break
            print_func("Invalid category. Please choose a listed category.")

        while True:
            status = input_func("Status (Completed/Pending): ").strip().title()
            if status in STATUSES:
                break
            print_func("Invalid status. Enter Completed or Pending.")

        tasks.append({"title": title, "category": category, "status": status})
    return tasks


def analyze_tasks(tasks):
    """Return totals, completion percentage, and category counts."""
    total = len(tasks)
    completed = sum(task["status"] == "Completed" for task in tasks)
    pending = sum(task["status"] == "Pending" for task in tasks)
    percentage = (completed / total * 100) if total else 0.0
    category_counts = {category: 0 for category in CATEGORIES}
    for task in tasks:
        category_counts[task["category"]] += 1

    return {
        "total": total,
        "completed": completed,
        "pending": pending,
        "completion_percentage": percentage,
        "category_counts": category_counts,
    }


def display_summary(summary, print_func=print):
    """Display the analysis in a readable report."""
    print_func("\n========== TASK SUMMARY REPORT ==========")
    print_func(f'Total tasks: {summary["total"]}')
    print_func(f'Completed tasks: {summary["completed"]}')
    print_func(f'Pending tasks: {summary["pending"]}')
    print_func(f'Completion rate: {summary["completion_percentage"]:.2f}%')
    print_func("\nTasks by category:")
    for category, count in summary["category_counts"].items():
        print_func(f"  {category}: {count}")


def main():
    tasks = collect_tasks()
    summary = analyze_tasks(tasks)
    display_summary(summary)


if __name__ == "__main__":
    main()
