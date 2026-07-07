# ==========================================
# Project : To-Do List Application
# Author  : Golla Ramesh Karthik Dheeraj
# Internship : Codveda Technologies
# ==========================================

import json
import os

FILE_NAME = "tasks.json"

if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w") as file:
        json.dump([], file)

def load_tasks():
    with open(FILE_NAME, "r") as file:
        return json.load(file)
    
def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

def menu():
    print("\n" + "=" * 45)
    print("         TO-DO LIST APPLICATION")
    print("=" * 45)
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Exit")
    print("=" * 45)

def add_task():
    tasks = load_tasks()

    task = input("Enter the task: ")

    tasks.append({
        "task": task,
        "completed": False
    })

    save_tasks(tasks)

    print("\nTask added successfully!")

def view_tasks():
    tasks = load_tasks()

    if not tasks:
        print("\nNo tasks available.")
        return

    print("\n========== YOUR TASKS ==========")

    for index, task in enumerate(tasks, start=1):

        status = "✔" if task["completed"] else "✘"

        print(f"{index}. {task['task']} [{status}]")

def mark_completed():

    tasks = load_tasks()

    if not tasks:
        print("\nNo tasks available.")
        return

    view_tasks()

    try:
        task_number = int(input("\nEnter task number to mark as completed: "))

        if 1 <= task_number <= len(tasks):
            tasks[task_number - 1]["completed"] = True
            save_tasks(tasks)
            print("\nTask marked as completed!")
        else:
            print("\nInvalid task number.")

    except ValueError:
        print("\nPlease enter a valid number.")

def delete_task():

    tasks = load_tasks()

    if not tasks:
        print("\nNo tasks available.")
        return

    view_tasks()

    try:
        task_number = int(input("\nEnter task number to delete: "))

        if 1 <= task_number <= len(tasks):
            deleted_task = tasks.pop(task_number - 1)
            save_tasks(tasks)
            print(f"\nTask '{deleted_task['task']}' deleted successfully!")
        else:
            print("\nInvalid task number.")

    except ValueError:
        print("\nPlease enter a valid number.")

while True:

    menu()

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
         mark_completed()

    elif choice == "4":
         delete_task()

    elif choice == "5":
        print("\nThank you for using the To-Do List Application!")
        break

    else:
        print("\nThis feature will be added in the next step.")