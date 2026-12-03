import asyncio
import time


# List to store tasks
tasks = []
execution_time = 0


# Async function to execute a task
async def run_task(task_name, duration):
    print(f"\n▶ Task '{task_name}' started...")
    
    await asyncio.sleep(duration)

    print(f"✅ Task '{task_name}' finished in {duration} seconds.")


# Add Task
def add_task():
    try:
        task_name = input("Enter Task Name: ").strip()

        if not task_name:
            raise ValueError("Task name cannot be empty.")

        duration = float(input("Enter Duration (seconds): "))

        if duration <= 0:
            raise ValueError("Duration must be greater than 0.")

        tasks.append({
            "name": task_name,
            "duration": duration
        })

        print("Task added successfully.")

    except ValueError as e:
        print("Error:", e)


# View Tasks
def view_tasks():
    if not tasks:
        print("\nNo tasks available.")
        return

    print("\n========== TASK LIST ==========")

    for i, task in enumerate(tasks, start=1):
        print(
            f"{i}. {task['name']} "
            f"(Duration: {task['duration']} sec)"
        )


# Run All Tasks Concurrently
async def run_all_tasks():
    global execution_time

    if not tasks:
        print("\nNo tasks to execute.")
        return

    print("\nStarting all tasks concurrently...\n")

    start_time = time.perf_counter()

    task_operations = [
        run_task(task["name"], task["duration"])
        for task in tasks
    ]

    await asyncio.gather(*task_operations)

    end_time = time.perf_counter()

    execution_time = end_time - start_time

    print("\n🎉 All tasks completed.")


# Display Summary
def execution_summary():
    print("\n========== EXECUTION SUMMARY ==========")

    print(f"Total Tasks      : {len(tasks)}")

    if execution_time > 0:
        print(f"Execution Time   : {execution_time:.2f} seconds")
    else:
        print("Execution Time   : Tasks not executed yet.")

    if tasks:
        print("\nTask Details:")

        for task in tasks:
            print(
                f"- {task['name']} "
                f"({task['duration']} sec)"
            )


# Main Menu
def main():
    print("=" * 40)
    print("         ASYNC TASK MANAGER")
    print("=" * 40)

    while True:
        print("\n1. Add Task")
        print("2. View Tasks")
        print("3. Run All Tasks")
        print("4. View Execution Summary")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_task()

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            asyncio.run(run_all_tasks())

        elif choice == "4":
            execution_summary()

        elif choice == "5":
            print("\nThank you for using Async Task Manager.")
            break

        else:
            print("Invalid choice. Please try again.")


# Program Entry Point
if __name__ == "__main__":
    main()