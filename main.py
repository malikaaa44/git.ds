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