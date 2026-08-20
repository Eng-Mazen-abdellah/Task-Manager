import json
TASKS_FILE="tasks.json"

def display_menu():
    print("\n====TASK MANAGER====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Complete Task")
    print("6. Exit")

def load_tasks (filename=TASKS_FILE):
    try:
        with open(filename,"r",encoding="utf-8") as file:
           loaded_tasks =json.load(file) 
    except FileNotFoundError:
        loaded_tasks =[]
    except json.JSONDecodeError:
        loaded_tasks =[]
    return loaded_tasks

def save_tasks (tasks, filename=TASKS_FILE) :
    with open(filename,"w",encoding="utf-8") as file: 
        json.dump(tasks, file, indent=4)

def find_tasks(tasks):
    try:
        in_task_id=int(input("Enter task ID: "))
    except ValueError:
        print("Please enter a valid number.")
        return
    for task in tasks :
        if task["id"]== in_task_id:
            return(task)
    print("No task with that ID.")
    return

def get_next_id(tasks):
    task_ids = [task["id"] for task in tasks]

    new_id = 1

    while new_id in task_ids:
        new_id += 1

    return new_id

def view_tasks(tasks):
    if not tasks:
        print("Not Found Tasks")
        return
    for task in tasks:
        print(task)

def add_tasks(tasks):
    title = input("Enter task title: ").strip()
    if not title:
        print("Title cannot be empty.")
        return
    
    new_task={
    "id" : get_next_id(tasks),
    "title" : title,
    "completed" : False 
    }

    tasks.append(new_task)
    save_tasks(tasks)
    print("Task added successfully.")

def update_task(tasks):
    selected_task = find_tasks(tasks)

    if selected_task is None:
        return

    new_title=input("Enter new title: ").strip()

    if not new_title:
        print("Title cannot be empty.")
        return
    selected_task["title"]=new_title

    save_tasks(tasks)
    print("Task updated successfully.")

def delete_task(tasks):
    selected_task = find_tasks(tasks)

    if selected_task is None:
        return

    tasks.remove(selected_task)
    save_tasks(tasks)
    print("Task deleted successfully.")

def complete_task(tasks):
    selected_task = find_tasks(tasks)

    if selected_task is None:
        return

    if selected_task["completed"]:
        print("Task is already completed.")
        return

    selected_task["completed"]=True
    save_tasks(tasks)

    print("Task completed successfully.")


def main():
    tasks = load_tasks()
    running = True

    while running:
        display_menu()

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_tasks(tasks)

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            update_task(tasks)

        elif choice == "4":
            delete_task(tasks)

        elif choice == "5":
            complete_task(tasks)

        elif choice == "6":
            running = False
            print("Goodbye!")

        else:
            print("Invalid option. Please choose from 1 to 6.")

main()