# Q11. Async Task Manager

# Concept: Functions, coroutines, and concurrent execution

# Requirements:

    # Create multiple asynchronous tasks.
    # Give each task a name.
    # Give each task a different duration.
    # Display task start messages.
    # Display task completion messages.
    # Run tasks concurrently.
    # Display a final completion message.

# Steps to Solve:

    # Create an async function that accepts a task name and duration.
    # Display the task name when it starts.
    # Wait for the given duration.
    # Display the completion message.
    # Create at least four task operations.
    # Use asyncio.gather() to run them concurrently.
    # Display a summary after all tasks finish.

#-------------------------------------------------------------------------------------------


import asyncio

async def perform_task(task_name, duration):
    print(f"{task_name} started...")

    await asyncio.sleep(duration)

    print(f"{task_name} completed in {duration} seconds.")

async def main():
    await asyncio.gather(
        perform_task("Download File", 2),
        perform_task("Upload Data", 4),
        perform_task("Send Email", 1),
        perform_task("Generate Report", 3)
    )

    print("\nAll tasks have been completed successfully!")

asyncio.run(main())