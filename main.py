# Student Task Manager

def main():
    tasks = []

    while True:
        print("\n==============================")
        print("     STUDENT TASK MANAGER")
        print("==============================")

        print("1. Add a task")
        print("2. View all tasks")
        print("3. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            task = input("Enter your task: ")
            tasks.append(task)

            print("\nTask added successfully!")

        elif choice == "2":
            print("\nYOUR TASKS")

            if len(tasks) == 0:
                print("No tasks available.")

            else:
                for index, task in enumerate(tasks, start=1):
                 print(index, task)

        elif choice == "3":
            print("\nGoodbye!")
            break

        else:
            print("\nInvalid choice!")


if __name__ == "__main__":
    main()