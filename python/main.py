# Simple To-Do List App

def show_menu():
    print("\n--- To-Do List ---")
    print("1. View tasks")
    print("2. Add task")
    print("3. Mark task as done")
    print("4. Delete task")
    print("5. Exit")


tasks = []

while True:
    show_menu()
    choice = input("Enter choice: ")

    if choice == "1":
        if not tasks:
            print("No tasks yet!")
        else:
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

    elif choice == "2":
        task = input("Enter task: ")
        tasks.append(task)
        print("Task added.")

    elif choice == "3":
        num = int(input("Enter task number to mark as done: "))
        if 0 < num <= len(tasks):
            tasks[num - 1] += " ✅"
            print("Task marked as done.")
        else:
            print("Invalid task number.")

    elif choice == "4":
        num = int(input("Enter task number to delete: "))
        if 0 < num <= len(tasks):
            tasks.pop(num - 1)
            print("Task deleted.")
        else:
            print("Invalid task number.")

    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, try again.")

