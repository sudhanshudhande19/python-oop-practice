# Q6. Run Two Tasks Concurrently

# Concept: asyncio.gather()

# Requirements:

    # Create two asynchronous tasks.
    # Give them different waiting times.
    # Run both tasks concurrently.
    # Display their start and completion messages.

# Steps to Solve:

    # Create two async functions.
    # Add a different asyncio.sleep() duration to each.
    # Create a main coroutine.
    # Use asyncio.gather() to run both.
    # Observe how their execution overlaps.

#-----------------------------------------------------------------------------------

import asyncio

async def task1():
    print('welcome')
    await asyncio.sleep(1)

async def task2():
    print('TO Houme')
    await asyncio.sleep(5)
    print('Thank You')

async def main():
    await asyncio.gather(task1(),task2())

asyncio.run(main())