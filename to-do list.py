 #!/usr/bin/env python3
"""
Simple CLI To-Do List
- View tasks
- Add new tasks
- Remove tasks (by number)
- Exit (tasks saved to tasks.json)
"""

import json
from pathlib import Path

DATA_FILE = Path("tasks.json")

def load_tasks():
    if DATA_FILE.exists():
        try:
            return json.loads(DATA_FILE.read_text(encoding="utf-8"))
        except Exception:
            return []
    return []

def save_tasks(tasks):
    DATA_FILE.write_text(json.dumps(tasks, ensure_ascii=False, indent=2), encoding="utf-8")

def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks yet. Add one!\n")
        return
    print("\nYour tasks:")
    for i, t in enumerate(tasks, start=1):
        print(f"  {i}. {t}")
    print()

def add_task(tasks):
    task = input("Enter new task: ").strip()
    if task:
        tasks.append(task)
        save_tasks(tasks)
        print("Task added.\n")
    else:
        print("Empty task not added.\n")

def remove_task(tasks):
    if not tasks:
        print("No tasks to remove.\n")
        return
    show_tasks(tasks)
    try:
        idx = input("Enter the number of the task to remove (or 'c' to cancel): ").strip()
        if idx.lower() == "c":
            print("Canceling.\n")
            return
        n = int(idx)
        if 1 <= n <= len(tasks):
            removed = tasks.pop(n-1)
            save_tasks(tasks)
            print(f"Removed: {removed}\n")
        else:
            print("Number out of range.\n")
    except ValueError:
        print("Please enter a valid number.\n")

def main():
    tasks = load_tasks()
    menu = (
        "Choose an option:\n"
        "  1) View tasks\n"
        "  2) Add task\n"
        "  3) Remove task\n"
        "  4) Exit\n"
    )

    while True:
        print(menu)
        choice = input("Enter choice (1-4): ").strip()
        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            remove_task(tasks)
        elif choice == "4":
            print("Goodbye — tasks saved.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3 or 4.\n")

if __name__ == "__main__":
    main()