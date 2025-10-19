# task_manager.py

tasks = []

def view_tasks():
    if not tasks:
        print("No tasks yet.")
    else:
        print("\nYour tasks:")
        for idx, task in enumerate(tasks, 1):
            print(f"{idx}. {task}")

def add_task():
    task = input("Enter a new task: ")
    tasks.append(task)
    print(f"Task '{task}' added!")

def remove_task():
    view_tasks()
    if tasks:
        try:
            num = int(input("Enter the task number to remove: "))
            removed = tasks.pop(num - 1)
            print(f"Removed task: {removed}")
        except (ValueError, IndexError):
            print("Invalid task number!")
