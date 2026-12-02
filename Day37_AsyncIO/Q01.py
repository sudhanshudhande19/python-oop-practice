# Q1. Create Your First Async Function

# Concept: async def

# Requirements:

    # Create an asynchronous function.
    # Display a welcome message.
    # Execute the coroutine.

# Steps to Solve:

    # Import the asyncio module.
    # Create a function using async def.
    # Display a welcome message inside it.
    # Use asyncio.run() to execute it.
    # Observe the output.

#----------------------------------------------------------------------------------------

import asyncio

async def task1():
    print('welcom')

asyncio.run(task1())