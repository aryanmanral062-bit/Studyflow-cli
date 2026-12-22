# Studyflow CLI — Student Task Manager

A simple command-line task manager in Python for students to track tasks, subjects, due dates, and completion status, persisted locally in JSON.

## Features

- **Add Task**: Create a task with a unique numeric ID, task name, title, subject, and due date (`dd/mm/yy`). New tasks start with `pending` status.
- **View Task**: Look up and display a task's details by its ID.
- **Update Task**: Change a task's status between `pending` and `completed`.
- **Delete Task**: Remove a task by ID with `yes/no` confirmation.
- **Persistent Storage**: Automatically loads from and saves to `tasks.json`.

## Project Structure

```text
student-task-manager/
├── task_manager.py
├── README.md
└── .gitignore
```

## Usage

Run the application with Python 3:

```bash
python task_manager.py
```

Follow the interactive menu:

1. Add task
2. View task
3. Update task
4. Delete task
5. Exit
