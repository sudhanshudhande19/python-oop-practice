# Q4. Create a Three-Second Timer

# Concept: Async delay and loops

# Requirements:

    # Display numbers from 1 to 3.
    # Wait one second between numbers.
    # Display a completion message.

# Steps to Solve:

    # Create an asynchronous function.
    # Use a loop from 1 to 3.
    # Display the current number.
    # Use await asyncio.sleep(1).
    # Display the final message.


#-------------------------------------------------------------------------------

import asyncio

async def task1():
    for i in range(1,3+1):
        print(i)
        await asyncio.sleep(1)

asyncio.run(task1())