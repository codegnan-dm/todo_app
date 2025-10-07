tasks = []

def show_tasks():
    if not tasks:
        print("\n No tasks yet!\n")

    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, 1):
            status = "Completed" if task["done"] else "Not Completed"
    print()

def add_task():
    name = input("Enter a task: ")
    tasks.append({"name": name, "done": False})
    print(f"Task: '{name}' added!\n")

def mark_done():
    show_tasks()
    try:
        task_no = int(input("Enter task number to mark done: "))
        tasks[task_no-1]["done"] = True
        print(f"Task '{tasks[task_no-1]['name']} marked as done!\n")
    except:
        print("Invalid number!\n")

def menu():
    while True:
        print("1.Show Tasks")
        print("2.Add Task")
        print("3.Mark Test as Done")
        print("4.Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            show_tasks()
        elif choice == "2":
            add_task()
        elif choice == "3":
            mark_done()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("invalid choice. Try again.\n")

if __name__ == "__main__":
    menu()