todo_list = []

while True:
    print("\n--- TO-DO LIST ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        task = input("Enter a new task: ")
        todo_list.append(task)
        print("Task added!")

    elif choice == '2':
        if len(todo_list) == 0:
            print("No tasks in the list.")
        else:
            print("\nYour Tasks:")
            for i, t in enumerate(todo_list, start=1):
                print(f"{i}. {t}")

    elif choice == '3':
        if len(todo_list) == 0:
            print("No tasks to delete.")
        else:
            task_no = int(input("Enter task number to delete: "))
            if 1 <= task_no <= len(todo_list):
                removed = todo_list.pop(task_no - 1)
                print(f"Task '{removed}' deleted!")
            else:
                print("Invalid task number!")

    elif choice == '4':
        print("Exiting To-Do List. Goodbye!")
        break

    else:
        print("Invalid choice! Please try again.")
