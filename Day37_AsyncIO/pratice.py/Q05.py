# Q5. Understand Sequential Execution

# Concept: Sequential asynchronous calls

# Requirements:

    # Create two asynchronous tasks.
    # Make the first task wait for two seconds.
    # Make the second task wait for one second.
    # Run them one after another.

# Steps to Solve:

    # Create two async functions.
    # Add the required asynchronous delays.
    # Create a main coroutine.
    # Await the first task.
    # Await the second task.
    # Observe the execution order and total duration.

#------------------------------------------------------------------------------------

import asyncio

async def task1():
    print('welcome')
    await asyncio.sleep(2)

async def task2():
    print('TO Houme')
    await asyncio.sleep(1)
    print('Thank You')

async def main():
    await asyncio.gather(task1(),task2())

asyncio.run(main())