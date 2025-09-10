import json
import os

FILE = "todos.json"

def load_tasks():
    """Load tasks from file (returns list)."""
    try:
        if os.path.exists(FILE):
            with open(FILE, "r") as f:
                return json.load(f)
    except Exception as e:
        print("Error loading tasks:", e)
    return []

def save_tasks(tasks):
    """Save tasks list to file."""
    try:
        with open(FILE, "w") as f:
            json.dump(tasks, f, indent=2)
    except Exception as e:
        print("Error saving tasks:", e)

def list_tasks(tasks):
    """Display tasks with status."""
    if not tasks:
        print("No tasks found.")
        return
    print("\nTo-Do List:")
    for i, t in enumerate(tasks, start=1):
        status = "Done" if t.get("done") else "Pending"
        print(f"{i}. {t.get('task')}  ({status})")
    print()

def add_task(tasks, text):
    """Append a new task."""
    tasks.append({"task": text, "done": False})

def mark_done(tasks, index):
    """Mark task at index done; return True if OK."""
    if 0 <= index < len(tasks):
        tasks[index]["done"] = True
        return True
    return False

def delete_task(tasks, index):
    """Delete task at index; return True if OK."""
    if 0 <= index < len(tasks):
        tasks.pop(index)
        return True
    return False

def main():
    tasks = load_tasks()
    while True:
        print("\n1. Add Task\n2. View Tasks\n3. Mark Task Complete\n4. Delete Task\n5. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            text = input("Enter task: ").strip()
            if text:
                add_task(tasks, text)
                save_tasks(tasks)
                print("Task added.")
            else:
                print("Empty task not added.")
        elif choice == "2":
            list_tasks(tasks)
        elif choice == "3":
            list_tasks(tasks)
            try:
                idx = int(input("Enter task number to mark complete: ")) - 1
                if mark_done(tasks, idx):
                    save_tasks(tasks)
                    print("Task marked complete.")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a number.")
        elif choice == "4":
            list_tasks(tasks)
            try:
                idx = int(input("Enter task number to delete: ")) - 1
                if delete_task(tasks, idx):
                    save_tasks(tasks)
                    print("Task deleted.")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a number.")
        elif choice == "5":
            save_tasks(tasks)
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
