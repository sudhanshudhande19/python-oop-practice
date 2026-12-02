# Q3. Create Two Coroutines

# Concept: Coroutines

# Requirements:

    # Create two asynchronous functions.
    # Display a different message in each function.
    # Execute both functions from a main coroutine.

# Steps to Solve:

    # Create the first async function.
    # Create the second async function.
    # Create a main() async function.
    # Await both functions from main().
    # Run the main coroutine.

#--------------------------------------------------------------------------------

import asyncio

async def task1():
    print('Chemristy')

async def task2():
    print('Maths')

async def main():
    await asyncio.gather(task1(),task2())

asyncio.run(main())