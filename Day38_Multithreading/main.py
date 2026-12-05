import asyncio  # for running tasks at the same time (async programming)
import time     # for getting the current time and measuring total time


# ==============================
# Async Task Manager
# ==============================

# This list stores all the tasks the user adds.
# Each task is a dictionary: {"name": ..., "duration": ...}
tasks = []

# This list stores the result of each task after we run them.
execution_results = []

# This stores how long it took to run all tasks together.
total_execution_time = 0


def display_welcome():
    # Print a simple heading when the program starts
    print("=" * 40)
    print("          ASYNC TASK MANAGER")
    print("=" * 40)


def add_task():
    # Add a new task to the tasks list
    try:
        # .strip() removes extra spaces from the start and end
        task_name = input("Enter task name: ").strip()

        # If the user typed nothing, show an error
        if not task_name:
            raise ValueError("Task name cannot be empty.")

        # Convert the input to a number (float allows values like 2.5)
        # If the user types text like "abc", Python raises a ValueError
        duration = float(input("Enter task duration (seconds): "))

        # A task cannot take zero or negative time
        if duration <= 0:
            raise ValueError("Duration must be greater than 0.")

        # Everything is valid, so save the task in the list
        tasks.append({
            "name": task_name,
            "duration": duration
        })

        print(f"Task '{task_name}' added successfully.\n")

    except ValueError as e:
        # Show the error message instead of crashing the program
        print(f"Error: {e}\n")


def view_tasks():
    # Show all tasks that the user has added

    # If the list is empty, tell the user and stop here
    if not tasks:
        print("No tasks available.\n")
        return

    print("\n----- TASK LIST -----")
    # enumerate gives us a number for each task (start=1 means numbering begins from 1)
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task['name']} ({task['duration']} sec)")
    print()


async def execute_task(name, duration):
    # This runs ONE task. "async" means it can run along with other tasks.

    # Note the time when the task starts
    start_time = time.strftime("%H:%M:%S")
    print(f"Task '{name}' started at {start_time}")

    # Pretend the task is working by waiting for "duration" seconds.
    # "await" lets other tasks run while this one is waiting.
    await asyncio.sleep(duration)

    # Note the time when the task finishes
    finish_time = time.strftime("%H:%M:%S")
    print(f"Task '{name}' finished at {finish_time}")

    # Save the result so we can show it later in the summary
    execution_results.append({
        "name": name,
        "duration": duration,
        "status": "Completed"
    })


async def run_tasks():
    # Run ALL tasks together at the same time

    # "global" lets us change the variable that is defined outside this function
    global total_execution_time

    # If there are no tasks, there is nothing to run
    if not tasks:
        print("No tasks available to run.\n")
        return

    # Remove old results from the previous run
    execution_results.clear()

    # Start the stopwatch
    start = time.perf_counter()

    # asyncio.gather starts all tasks together and waits until all of them finish.
    # The list comprehension creates one execute_task() for every task in the list.
    # The * sign unpacks that list into separate arguments for gather.
    await asyncio.gather(
        *[
            execute_task(task["name"], task["duration"])
            for task in tasks
        ]
    )

    # Stop the stopwatch
    end = time.perf_counter()

    # Total time = end time - start time
    # (Because tasks run together, this is about equal to the longest task, not the sum)
    total_execution_time = end - start

    print(f"\nAll tasks completed.")
    print(f"Total Execution Time: {total_execution_time:.2f} seconds\n")


def execution_summary():
    # Show the results of the last run

    # If no tasks have been run yet, there is nothing to show
    if not execution_results:
        print("⚠ No execution data available.\n")
        return

    print("\n========== EXECUTION SUMMARY ==========")

    # Print each task's name, duration and status
    for index, result in enumerate(execution_results, start=1):
        print(
            f"{index}. Task: {result['name']} | "
            f"Duration: {result['duration']} sec | "
            f"Status: {result['status']}"
        )

    # :.2f means show the number with 2 digits after the decimal point
    print(f"\nTotal Execution Time: {total_execution_time:.2f} seconds")
    print("=" * 38)
    print()


def delete_task():
    # Remove a task from the list

    # If the list is empty, there is nothing to delete
    if not tasks:
        print("No tasks available to delete.\n")
        return

    # Show the tasks first so the user can see the numbers
    view_tasks()

    try:
        # Ask which task number to delete (must be a whole number)
        choice = int(input("Enter task number to delete: "))

        # Check that the number is inside the valid range
        if choice < 1 or choice > len(tasks):
            raise ValueError("Invalid task number.")

        # List index starts from 0, but the user sees numbers from 1,
        # so we use choice - 1. pop() removes the item and gives it back.
        removed = tasks.pop(choice - 1)

        print(f"Task '{removed['name']}' deleted successfully.\n")

    except ValueError as e:
        # Handles both wrong input (like "abc") and invalid task numbers
        print(f"Error: {e}\n")


def menu():
    # Main menu. It keeps repeating until the user chooses Exit.
    while True:

        print("1. Add Task")
        print("2. View Tasks")
        print("3. Run All Tasks")
        print("4. View Execution Summary")
        print("5. Delete Task")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_task()

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            # run_tasks is an async function, so we need asyncio.run()
            # to start it from normal (non-async) code
            asyncio.run(run_tasks())

        elif choice == "4":
            execution_summary()

        elif choice == "5":
            delete_task()

        elif choice == "6":
            print("Thank you for using Async Task Manager.")
            break  # stop the loop and end the program

        else:
            # The user typed something that is not 1 to 6
            print("Invalid choice. Try again.\n")


# Program starts here: show the heading, then open the menu
display_welcome()
menu()