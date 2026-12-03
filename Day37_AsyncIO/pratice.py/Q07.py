# Q7. Run Three Tasks Concurrently

# Concept: Multiple coroutines

# Requirements:

    # Create three async tasks.
    # Give each task a different name.
    # Use different waiting durations.
    # Run all three concurrently.

# Steps to Solve:

    # Create three async functions.
    # Display a starting message in each.
    # Add different asynchronous delays.
    # Use asyncio.gather().
    # Display a final message after all tasks complete.

#----------------------------------------------------------------------------------------------

import asyncio

async def task1():
    print('welcome')
    await asyncio.sleep(3)

async def task2():
    print('India')
    await asyncio.sleep(4)

async def task3():
    print('Thank you')

async def main():
    await asyncio.gather(task1(),task2(),task3())

asyncio.run(main())