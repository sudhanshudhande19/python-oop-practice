import multiprocessing
import time
import os

tasks = []


def worker(task_name, numbers, queue):
    process = multiprocessing.current_process()

    print(f"\nTask Started : {task_name}")
    print(f"Process Name : {process.name}")
    print(f"Process ID   : {os.getpid()}")

    total = sum(num ** 2 for num in numbers)

    time.sleep(2)

    print(f"Task Completed : {task_name}")

    queue.put((task_name, total))


def square(num):
    return num * num


def add_task():
    name = input("Enter Task Name: ").strip()

    if not name:
        print("Invalid task name!")
        return

    try:
        data = input(
            "Enter numbers separated by space: "
        ).split()

        numbers = [int(i) for i in data]

        if not numbers:
            print("Task must contain numbers!")
            return

        tasks.append((name, numbers))
        print("Task Added Successfully!")

    except ValueError:
        print("Invalid numbers entered!")


def view_tasks():
    if not tasks:
        print("No tasks available.")
        return

    print("\n----- TASK LIST -----")

    for i, (name, nums) in enumerate(tasks, start=1):
        print(f"{i}. {name} -> {nums}")


def run_processes():
    if not tasks:
        print("No tasks available.")
        return

    queue = multiprocessing.Queue()

    processes = []

    for name, nums in tasks:
        p = multiprocessing.Process(
            target=worker,
            args=(name, nums, queue)
        )

        processes.append(p)
        p.start()

    results = []

    for _ in tasks:
        results.append(queue.get())

    for p in processes:
        p.join()

    print("\n----- PROCESS RESULTS -----")

    grand_total = 0

    for task_name, result in results:
        print(f"{task_name}: {result}")
        grand_total += result

    print(f"\nTotal Processing Result = {grand_total}")


def calculate_pool():
    try:
        nums = list(
            map(
                int,
                input(
                    "Enter numbers: "
                ).split()
            )
        )

        with multiprocessing.Pool() as pool:
            results = pool.map(square, nums)

        print("Squares:", results)

    except ValueError:
        print("Invalid input!")


def cpu_info():
    print(
        f"Available CPUs: "
        f"{multiprocessing.cpu_count()}"
    )


def task_summary():
    print("\n----- TASK SUMMARY -----")
    print(f"Total Tasks: {len(tasks)}")

    for name, nums in tasks:
        print(
            f"Task Name: {name} | "
            f"Numbers: {nums}"
        )


if __name__ == "__main__":

    while True:

        print("\n=====================================")
        print("     MULTIPROCESSING TASK MANAGER")
        print("=====================================")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Run Processes")
        print("4. Calculate Squares Using Pool")
        print("5. View CPU Count")
        print("6. View Task Summary")
        print("7. Exit")

        choice = input(
            "\nEnter your choice: "
        )

        if choice == "1":
            add_task()

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            run_processes()

        elif choice == "4":
            calculate_pool()

        elif choice == "5":
            cpu_info()

        elif choice == "6":
            task_summary()

        elif choice == "7":
            print("Exiting Program...")
            break

        else:
            print("Invalid Choice!")