todo = []

def menu():
    print("\nTo-Do List")
    print("1. Add task")
    print("2. View tasks")
    print("3. Update task")
    print("4. Mark task as done")
    print("5. Delete task")
    print("6. Exit")

while True:
    menu()
    choice = input("Enter choice: ")

    if choice == "1":
        task = input("Enter task: ")
        todo.append({"name": task, "status": "Pending"})
        print("Task added.")

    elif choice == "2":
        if len(todo) == 0:
            print("No tasks found.")
        else:
            for i in range(len(todo)):
                print(i + 1, ".", todo[i]["name"], "-", todo[i]["status"])

    elif choice == "3":
        if len(todo) == 0:
            print("No tasks to update.")
        else:
            num = int(input("Enter task number: ")) - 1
            if num >= 0 and num < len(todo):
                new_name = input("Enter new task name: ")
                todo[num]["name"] = new_name
                print("Task updated.")
            else:
                print("Invalid task number.")

    elif choice == "4":
        if len(todo) == 0:
            print("No tasks available.")
        else:
            num = int(input("Enter task number: ")) - 1
            if num >= 0 and num < len(todo):
                todo[num]["status"] = "Completed"
                print("Task marked as completed.")
            else:
                print("Invalid task number.")

    elif choice == "5":
        if len(todo) == 0:
            print("No tasks to delete.")
        else:
            num = int(input("Enter task number: ")) - 1
            if num >= 0 and num < len(todo):
                todo.pop(num)
                print("Task deleted.")
            else:
                print("Invalid task number.")

    elif choice == "6":
        print("Exiting program.")
        break

    else:
        print("Wrong choice, try again.")
