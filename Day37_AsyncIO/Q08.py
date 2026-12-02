# Q9. Measure Asynchronous Execution Time

# Concept: time.perf_counter()

# Requirements:

    # Measure the time taken by asynchronous tasks.
    # Run two tasks concurrently.
    # Display the total execution time.

# Steps to Solve:

    # Import asyncio and time.
    # Create two asynchronous tasks.
    # Record the starting time using time.perf_counter().
    # Run both tasks using asyncio.gather().
    # Record the ending time.
    # Calculate and display the elapsed time.

#-------------------------------------------------------------------------------------------------------

import asyncio
import time

async def task1():
    print("Task 1 started")
    await asyncio.sleep(2)
    print("Task 1 completed")

async def task2():
    print("Task 2 started")
    await asyncio.sleep(3)
    print("Task 2 completed")

async def main():
    start_time = time.perf_counter()

    await asyncio.gather(
        task1(),
        task2()
    )

    end_time = time.perf_counter()

    print(f"\nTotal execution time: {end_time - start_time:.2f} seconds")

asyncio.run(main())