from datetime import datetime
import json

tasks = {}

# Load previously saved tasks
try:
    with open("tasks.json", "r") as file:
        loaded_tasks = json.load(file)

    # Convert task IDs from strings to integers
    for task_id, task_data in loaded_tasks.items():
        tasks[int(task_id)] = task_data

except FileNotFoundError:
    print("No previous tasks found. Starting fresh.")


while True:
    print("\n1. Add task")
    print("2. View task")
    print("3. Update task")
    print("4. Delete task")
    print("5. Exit")

    # Main menu validation
    try:
        choice = int(input("Enter your choice: "))

        if choice < 1 or choice > 5:
            print("Invalid choice. Enter a number between 1 and 5.")
            continue

    except ValueError:
        print("Invalid input. Please enter a numeric choice.")
        continue

    # Exit
    if choice == 5:
        print("Exiting the application...")
        break

    # Add Task
    elif choice == 1:

        # Task ID validation
        while True:
            try:
                task_id = int(input("Enter ID: "))

            except ValueError:
                print("Invalid input. Enter a valid task ID.")
                continue

            if task_id in tasks:
                print("Task ID already exists. Enter another ID.")
                continue

            break

        # Task name validation
        while True:
            task_name = input("Enter task name: ")

            if task_name.strip() == "":
                print("Task name cannot be empty.")
            else:
                break

        # Title validation
        while True:
            title = input("Enter title: ")

            if title.strip() == "":
                print("Title cannot be empty.")
            else:
                break

        # Subject validation
        while True:
            subject = input("Enter subject: ")

            if subject.strip() == "":
                print("Subject cannot be empty.")
            else:
                break

        # Default status
        status = "pending"

        # Date validation
        while True:
            date = input("Enter date (dd/mm/yy): ").strip()

            try:
                datetime.strptime(date, "%d/%m/%y")
                break

            except ValueError:
                print("Invalid date. Enter a valid date in dd/mm/yy format.")

        # Insert task into dictionary
        tasks[task_id] = {
            "task name": task_name.strip(),
            "title": title.strip(),
            "subject": subject.strip(),
            "date": date,
            "status": status
        }

        # Save tasks into JSON file
        with open("tasks.json", "w") as file:
            json.dump(tasks, file, indent=4)

        print("Task added successfully!")
        print(json.dumps(tasks, indent=4))

    # View Task
    elif choice == 2:

        try:
            task_id = int(input("Enter task ID to view: "))

        except ValueError:
            print("Invalid input. Enter a valid task ID.")
            continue

        if task_id in tasks:
            print(f"\nTask ID: {task_id}")
            print(f"Task Name: {tasks[task_id]['task name']}")
            print(f"Title: {tasks[task_id]['title']}")
            print(f"Subject: {tasks[task_id]['subject']}")
            print(f"Date: {tasks[task_id]['date']}")
            print(f"Status: {tasks[task_id]['status']}")

        else:
            print("Task not found.")

    # Update Task
    elif choice == 3:

        try:
            task_id = int(input("Enter task ID to update: "))

        except ValueError:
            print("Invalid input. Enter a valid task ID.")
            continue

        if task_id in tasks:

            while True:
                new_status = input(
                    "Enter new status (pending/completed): "
                ).strip().lower()

                if new_status == "pending" or new_status == "completed":
                    break
                else:
                    print("Invalid status. Enter pending or completed.")

            tasks[task_id]["status"] = new_status

            with open("tasks.json", "w") as file:
                json.dump(tasks, file, indent=4)

            print(f"Task ID: {task_id} updated successfully!")

        else:
            print("Task not found.")

    # Delete Task
    elif choice == 4:

        try:
            task_id = int(input("Enter task ID to delete: "))

        except ValueError:
            print("Invalid input. Enter a valid task ID.")
            continue

        if task_id in tasks:

            confirmation = input(
                "Are you sure you want to delete this task? (yes/no): "
            ).strip().lower()

            if confirmation == "yes":
                del tasks[task_id]

                with open("tasks.json", "w") as file:
                    json.dump(tasks, file, indent=4)

                print(f"Task ID: {task_id} deleted successfully!")

            elif confirmation == "no":
                print("Deletion cancelled.")
                
            else:
                print("Invalid confirmation. Task was not deleted.")
        else:
            print("Task not found.")
