tasks = []

while True:
    print("\n=== TASK MANAGER ===")
    print("1. Add a task")
    print("2. Display all tasks")
    print("3. Search for a task")
    print("4. Edit a task")
    print("0. Exit")

    choice = input("Your choice: ")

    if choice == "1":
        title = input("Task title: ")
        if title.strip() == "":
            print("Task title cannot be empty.")
        else:
            tasks.append(title)
            print("Task added successfully.")

    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            for i in range(len(tasks)):
                print(i + 1, "-", tasks[i])

    elif choice == "3":
        keyword = input("Enter a keyword: ")
        found = False
        for i in range(len(tasks)):
            if keyword.lower() in tasks[i].lower():
                print(i + 1, "-", tasks[i])
                found = True
        if not found:
            print("No task found.")

    elif choice == "4":
        if len(tasks) == 0:
            print("No tasks available to edit.")
        else:
            for i in range(len(tasks)):
                print(i + 1, "-", tasks[i])
            num = input("Enter task number to edit: ")
            if num.isdigit() and 1 <= int(num) <= len(tasks):
                new_title = input("Enter new title: ")
                if new_title.strip() == "":
                    print("Task title cannot be empty.")
                else:
                    tasks[int(num) - 1] = new_title
                    print("Task updated successfully.")
            else:
                print("Invalid task number.")

    elif choice == "0":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")
def edit_task(tasks):
    if not tasks:
        print("No tasks available to edit.")
        return

    for i, task in enumerate(tasks, start=1):
        status = "Completed" if task.get("completed") else "To Do"
        print(f"{i}. {task['title']} [{status}]")

    try:
        choice = int(input("Enter the task number to edit: "))
        if choice < 1 or choice > len(tasks):
            print("Invalid task number. Please try again.")
            return

        new_title = input("Enter the new task title: ").strip()
        if not new_title:
            print("Task title cannot be empty.")
            return

        tasks[choice - 1]["title"] = new_title
        print("Task updated successfully!")
    except ValueError:
        print("Invalid input. Please enter a valid number.")