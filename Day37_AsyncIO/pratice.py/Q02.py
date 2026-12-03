# Q2. Use await asyncio.sleep()

# Concept: Asynchronous delay

# Requirements:

    # Display a starting message.
    # Wait for three seconds asynchronously.
    # Display a completion message.

# Steps to Solve:

    # Import asyncio.
    # Create an asynchronous function.
    # Display the starting message.
    # Use await asyncio.sleep(3).
    # Display the completion message

#----------------------------------------------------------------------------------------------.

import asyncio

async def task1():
    print('Start The Task')
    await asyncio.sleep(3)
    print('complete The Task')

asyncio.run(task1())