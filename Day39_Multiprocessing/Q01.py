# Concept: multiprocessing.Process()

# Requirements:

    # Import the multiprocessing module.
    # Create a normal function.
    # Create a child process.
    # Start the process.
    # Wait for completion.

# Steps to Solve:

    # Import multiprocessing.
    # Create a function called task.
    # Display a message inside the function.
    # Add the main guard.
    # Create a process using Process().
    # Start it using start().
    # Wait using join().

# --------------------------------------------------------------------------------------

import multiprocessing

def task():
    print('Start The Funcation')

if __name__ == "__main__":
    p1 = multiprocessing.Process(target=task)

    p1.start()
    p1.join()

    print('End the Funcation')