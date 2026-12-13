# Q2. Use the join() Method

# Concept: Thread synchronization

# Requirements:

    # Create one worker thread.
    # Add a two-second delay.
    # Wait for the thread to finish.
    # Display a final message.

# Steps to Solve:

    # Import threading and time.
    # Create a worker function.
    # Add time.sleep(2).
    # Create and start a thread.
    # Use join().
    # Display a message after the thread completes.

#--------------------------------------------------------------------------------------

import threading
import time

def task():
    print('start the thread task')
    time.sleep(2)

t1 = threading.Thread(target=task)
t1.start()
t1.join()

import threading

def task():
    print('Start the task')

t1 = threading.Thread(target=task)
t1.start()