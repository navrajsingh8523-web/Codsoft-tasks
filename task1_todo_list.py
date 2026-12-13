"""
Task 1: To-Do List Application
Lets users add, view, update, complete, and delete tasks.
Tasks are saved to a JSON file so they persist between runs.
"""

import json
import os

DATA_FILE = "todo_tasks.json"


def load_tasks():
    """Load tasks from the JSON file, or return an empty list if none exists."""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_tasks(tasks):
    """Write all tasks to the JSON file."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2)


def show_tasks(tasks):
    """Print every task with its number and completion status."""
    if not tasks:
        print("\nYour to-do list is empty.")
        return
    print("\nYour To-Do List:")
    for number, task in enumerate(tasks, start=1):
        status = "[x]" if task["done"] else "[ ]"
        print(f"  {number}. {status} {task['title']}")


def ask_task_number(tasks, action):
    """Show the list, then ask which task number to act on. Returns a 0-based index or None."""
    show_tasks(tasks)
    if not tasks:
        return None
    try:
        number = int(input(f"\nEnter the task number to {action}: "))
        if 1 <= number <= len(tasks):
            return number - 1
    except ValueError:
        pass
    print("Invalid task number.")
    return None


def main():
    tasks = load_tasks()
    menu = (
        "\n========== TO-DO LIST =========="
        "\n1. View tasks"
        "\n2. Add task"
        "\n3. Update task"
        "\n4. Mark task as done"
        "\n5. Delete task"
        "\n6. Exit"
        "\n================================"
    )

    while True:
        print(menu)
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            show_tasks(tasks)

        elif choice == "2":
            title = input("Enter the new task: ").strip()
            if title:
                tasks.append({"title": title, "done": False})
                save_tasks(tasks)
                print("Task added.")
            else:
                print("A task cannot be empty.")

        elif choice == "3":
            index = ask_task_number(tasks, "update")
            if index is not None:
                new_title = input("Enter the new title: ").strip()
                if new_title:
                    tasks[index]["title"] = new_title
                    save_tasks(tasks)
                    print("Task updated.")
                else:
                    print("Title cannot be empty. No changes made.")

        elif choice == "4":
            index = ask_task_number(tasks, "mark as done")
            if index is not None:
                tasks[index]["done"] = True
                save_tasks(tasks)
                print("Task marked as done.")

        elif choice == "5":
            index = ask_task_number(tasks, "delete")
            if index is not None:
                removed = tasks.pop(index)
                save_tasks(tasks)
                print(f"Deleted: {removed['title']}")

        elif choice == "6":
            print("Goodbye! Your tasks have been saved.")
            break

        else:
            print("Invalid option. Please choose a number from 1 to 6.")


if __name__ == "__main__":
    main()
