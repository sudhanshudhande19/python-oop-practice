# Q3. Create Two Threads

# Concept: Multiple threads

# Requirements:

    # Create two different functions.
    # Create one thread for each function.
    # Start both threads.
    # Wait for both threads to complete.

# Steps to Solve:

    # Create two functions.
    # Create two thread objects.
    # Start both threads.
    # Call join() on both.
    # Display a final message.

#----------------------------------------------------------------------------

import threading
import time

def task(no):
    print(f'Start the Task1 wait for {no} second')
    time.sleep(no)

def task2(no):
    print(f'start the Task 2 wait for {no} second')
    time.sleep(no)

t1 = threading.Thread(target=task,args=(5,))
t2 = threading.Thread(target=task2,args=(3,))

t1.start()
t2.start()

t1.join()
t2.join()