# Q1. Create Your First Thread

# Concept: threading.Thread()

# Requirements:

    # Import the threading module.
    # Create a normal function.
    # Create a thread for that function.
    # Start the thread.
    # Display a message from the main program.

# Steps to Solve:

    # Import threading.
    # Create a function called task.
    # Display a message inside the function.
    # Create a thread using threading.Thread().
    # Start the thread using start().
    # Observe the output.

#-----------------------------------------------------------------------------------------

import threading

def task():
    print('Start the task')

t1 = threading.Thread(target=task)
t1.start()