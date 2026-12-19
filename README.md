
<div align="center">
  

<img src="assets/header.svg" width="100%" alt="Task Manager Header"/>

<h2>🚀 Python CLI Task Manager</h2>

<p>
A simple and powerful command-line application
to organize, manage, and track your daily tasks.
</p>


<img src="assets/success.svg" width="300" alt="Task Completed"/>

</div>




## 🌐 Live Website Preview

[![Live Demo](https://img.shields.io/badge/Live-Demo-brightgreen?style=for-the-badge)](https://zahidabashir1124.github.io/python-cli-task-manager/interface.html)

[Click Here to View My Project](https://zahidabashir1124.github.io/python-cli-task-manager/interface.html)

# Python CLI Task Manager

A beginner-friendly Python command-line project containing two separate programs. The first program lets a user manage a to-do list during one session, while the second collects task records and produces a summary report. Tasks are stored in memory; they are not saved after Program 1 exits.

## Description of Both Programs

### 1. `task_manager.py` — CLI Task Manager

This interactive menu-driven application allows users to:
- Add a task with a title, description, and category.
- View all tasks and see the total task count.
- Search task titles and descriptions using a keyword (case-insensitive).
- Change a task's status between `Pending` and `Completed`.
- Delete a task using its ID.
- View total, completed, and pending task counts.
- Exit the application.

Available categories: `Work`, `Study`, `Personal`, and `Other`. Empty titles/descriptions and invalid categories are rejected. Task IDs are assigned automatically.

### 2. `task_summary_analyzer.py` — Task Summary Analyzer

This separate program asks how many tasks the user wants to enter, then collects each task's title, category, and status. It validates the inputs and displays:
- Total number of tasks.
- Number of completed and pending tasks.
- Completion percentage.
- Number of tasks in each category.

A zero-task input is supported and displays a 0.00% completion rate.

## Python Concepts Used

- **Variables and data types:** Strings, integers, floats, booleans, lists, and dictionaries store input and task information.
- **Lists:** Hold multiple task records.
- **Dictionaries:** Represent each task using named fields such as title, category, and status.
- **Tuples:** Store the fixed category and status choices.
- **Functions:** Separate operations into reusable, understandable blocks.
- **Conditionals (`if/elif/else`):** Control menus, validation, and task status logic.
- **Loops (`while` and `for`):** Keep the menu running, collect task input, and process records.
- **Exception handling (`try/except`):** Handle invalid numeric input and invalid task data.
- **List comprehensions and `sum()`:** Search and count matching task records.
- **String methods:** `strip()`, `title()`, and `casefold()` normalize and validate text.
- **Main guard:** `if __name__ == "__main__":` allows each file to be run directly or imported for testing.

## How to Run Both Programs

### Requirements
- Python 3.8 or newer.
- No third-party packages are required.

### Download or clone the repository

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/python-cli-task-manager.git
cd python-cli-task-manager
```

### Run Program 1

```bash
python task_manager.py
```

On some systems, use `python3 task_manager.py`.

### Run Program 2

```bash
python task_summary_analyzer.py
```

On some systems, use `python3 task_summary_analyzer.py`.

Run each command separately. The programs are independent and do not share or persist task data.

## Sample Input and Output

### Program 1: `task_manager.py`

Example interaction (user input is shown after each prompt):

```text
========== CLI TASK MANAGER ==========
1. Add task
2. View all tasks
3. Search tasks
4. Update task status
5. Delete task
6. Show task counts
7. Exit
Enter your choice (1-7): 1
Enter task title: Complete Python assignment
Enter task description: Finish CLI task manager
Enter category ('Work', 'Study', 'Personal', 'Other'): Study
Task "Complete Python assignment" added successfully (ID: 1).

Enter your choice (1-7): 2

--- Task List ---
ID: 1 | Title: Complete Python assignment | Category: Study | Status: Pending
  Description: Finish CLI task manager
Total tasks: 1

Enter your choice (1-7): 7
Thank you for using the CLI Task Manager. Goodbye!
```

### Program 2: `task_summary_analyzer.py`

Example input:

```text
How many tasks do you want to enter? 3

Task 1
Task title: Complete assignment
Category ('Work', 'Study', 'Personal', 'Other'): Study
Status (Completed/Pending): Completed

Task 2
Task title: Prepare presentation
Category ('Work', 'Study', 'Personal', 'Other'): Work
Status (Completed/Pending): Pending

Task 3
Task title: Read a book
Category ('Work', 'Study', 'Personal', 'Other'): Personal
Status (Completed/Pending): Completed
```

Corresponding output:

```text
========== TASK SUMMARY REPORT ==========
Total tasks: 3
Completed tasks: 2
Pending tasks: 1
Completion rate: 66.67%

Tasks by category:
  Work: 1
  Study: 1
  Personal: 1
  Other: 0
```

## Unit Cases & Test Cases with Test Results

The following tests were executed against the submitted Python files using Python's `unittest` framework and a command-line integration test. A test is marked Passed only when its assertion completed successfully.

### Program 1 — Task Manager

| Test scenario | Expected result | Actual result | Status |
|---|---|---|---|
| Add a valid task | Task is added with an ID and Pending status | Task added; ID 1 and Pending status verified | Pass |
| Empty task title | Reject input with validation error | `ValueError` raised | Pass |
| Empty task description | Reject input with validation error | `ValueError` raised | Pass |
| Invalid category | Reject category | `ValueError` raised | Pass |
| View empty task list | Display no-tasks message | `No tasks found.` displayed | Pass |
| Search existing task | Return matching task | One matching task returned | Pass |
| Search non-existing task | Return no matches | Empty result returned | Pass |
| Update task status | Change Pending to Completed | Status updated and verified | Pass |
| Delete task | Remove task by ID | Task removed; empty list verified | Pass |
| Invalid menu option | Display validation message | Invalid-option message displayed | Pass |
| Exit application | End application with goodbye message | Goodbye message displayed; process exited | Pass |

### Program 2 — Task Summary Analyzer

| Test scenario | Expected result | Actual result | Status |
|---|---|---|---|
| Enter multiple valid tasks | Collect all valid records | Three records analyzed successfully | Pass |
| Enter zero tasks | Show zero totals and 0% completion | Total 0 and 0.0% verified | Pass |
| Enter empty task title | Ask again until title is valid | Empty title rejected; valid retry accepted | Pass |
| Invalid category | Ask again until category is valid | Invalid category rejected; valid retry accepted | Pass |
| Invalid status | Ask again until status is valid | Invalid status rejected; valid retry accepted | Pass |
| All tasks completed | Show 100% completion | 100.0% verified | Pass |
| All tasks pending | Show 0% completion | 0.0% verified | Pass |
| Mixed completed and pending | Calculate correct completion rate | 1 of 2 completed; 50.0% verified | Pass |
| Multiple tasks in same category | Count all tasks in that category | Two Study tasks counted | Pass |
| Negative task count (boundary) | Reject negative count and ask again | Negative value rejected; zero accepted | Pass |

### Executed Test Run

```text
Spreadsheet runtime warmup failed during python startup
Traceback (most recent call last):
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/patches/warm_spreadsheet_runtime_on_startup.py", line 26, in warm_spreadsheet_runtime_on_startup
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 785, in warm_spreadsheet_runtime
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 718, in _warm_feature_flows
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 509, in _warm_drawing_and_image_flows
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/generated/interface/models.py", line 32861, in bring_to_front
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/rpc/remote.py", line 764, in __call__
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/rpc/client.py", line 175, in call
artifact_tool.rpc.client.RemoteError: Element ordering requires an owning element collection.
test_all_completed_100_percent (__main__.AnalyzerTests.test_all_completed_100_percent) ... ok
test_all_pending_zero_percent (__main__.AnalyzerTests.test_all_pending_zero_percent) ... ok
test_input_validation_empty_title_invalid_category_status (__main__.AnalyzerTests.test_input_validation_empty_title_invalid_category_status) ... ok
test_mixed_completion (__main__.AnalyzerTests.test_mixed_completion) ... ok
test_multiple_valid_tasks_and_same_category (__main__.AnalyzerTests.test_multiple_valid_tasks_and_same_category) ... ok
test_negative_task_count_rejected_then_zero_accepted (__main__.AnalyzerTests.test_negative_task_count_rejected_then_zero_accepted) ... ok
test_zero_tasks (__main__.AnalyzerTests.test_zero_tasks) ... ok
test_add_valid_task (__main__.TaskManagerTests.test_add_valid_task) ... ok
test_delete_task (__main__.TaskManagerTests.test_delete_task) ... ok
test_empty_title_and_description_rejected (__main__.TaskManagerTests.test_empty_title_and_description_rejected) ... ok
test_invalid_category_rejected (__main__.TaskManagerTests.test_invalid_category_rejected) ... ok
test_menu_invalid_option_and_exit (__main__.TaskManagerTests.test_menu_invalid_option_and_exit) ... ok
test_search_existing_and_missing (__main__.TaskManagerTests.test_search_existing_and_missing) ... ok
test_update_status (__main__.TaskManagerTests.test_update_status) ... ok
test_view_empty_list (__main__.TaskManagerTests.test_view_empty_list) ... ok

----------------------------------------------------------------------
Ran 15 tests in 3.754s

OK
```

**Test run exit code:** `0`

These results are from the automated test run performed while preparing this project. You should also manually run both programs and try the menu/input scenarios on your own computer before submission.

## Author Details

Update the placeholders below with your own details before publishing:

- **GitHub Username:** `zahidabashir1124!`
- **GitHub Repository URL:** `https://github.com/zahidabashir1124/python-cli-task-manager`
- **Email Address:** `zahidabashir1124@gmail.com`


## Project Structure

```text
python-cli-task-manager/
│
├── assets/
│   ├── success.svg
│   └── header.svg
│
├── task_manager.py
├── task_summary_analyzer.py
└── README.md
```



