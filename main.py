tasks = []
while True:
    print("\n=== TASK MANAGER ===")
    print("1. Add a task")
    print("2. Search for a task")
    choice = input("Your choice: ")
    if choice == "1":
        title = input("Task title: ")
        if title.strip() == "":
            print("Task title cannot be empty.")
        else:
            tasks.append(title)
            print("Task added successfully.")
    elif choice == "2":
        keyword = input("Enter a keyword: ")
        found = False
        for i in range(len(tasks)):
            if keyword.lower() in tasks[i].lower():
                print(i + 1, "-", tasks[i])
                found = True
        if found == False:
            print("No task found.")
    else:
        print("Invalid choice.")