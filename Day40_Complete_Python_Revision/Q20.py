# Q20. Compare AsyncIO, Threading and Multiprocessing

# Write a comparison program or notes.

# Steps:

    # Explain synchronous and asynchronous execution.
    # Explain how threads work.
    # Explain how separate processes work.
    # Identify I/O-bound and CPU-bound tasks.
    # Give one practical example for each approach.
    # Explain why these approaches are not interchangeable in every situation.

# --------------------------------------------------------------------------------------------------------

import asyncio

async def task(name):
    print(f"{name} started")
    await asyncio.sleep(2)
    print(f"{name} completed")

async def main():
    await asyncio.gather(
        task("Task 1"),
        task("Task 2"),
        task("Task 3")
    )

asyncio.run(main())