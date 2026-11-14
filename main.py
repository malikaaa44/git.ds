tasks = []
while True:
    print("\n=== TASK MANAGER ===")
    print("1. Add a task")
    choice = input("Your choice: ")
    if choice == "1":
        title = input("Task title: ")
        if title.strip() == "":
            print("Task title cannot be empty.")
        else:
            tasks.append(title)
            print("Task added successfully.")
    else:
        print("Invalid choice.")