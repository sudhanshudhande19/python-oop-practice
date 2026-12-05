# Q6. Run Three Threads

# Concept: Concurrent execution

# Requirements:

    # Create three different worker functions.
    # Give each function a different delay.
    # Run all three using separate threads.
    # Wait for every thread to complete.

# Steps to Solve:

    # Create three functions.
    # Add different time.sleep() durations.
    # Create three thread objects.
    # Start all threads.
    # Join all threads.
    # Display a completion message.

#----------------------------------------------------------------------------

import threading
import time

def task1(no):
    print(f'start the task 1 but wait for {no} sconde')
    time.sleep(no)

def task2(no):
    print(f'start the task 2 but wait for {no} sconde')
    time.sleep(no)

def task3(no):
    print(f'start the task 3 but wait for {no} sconde')
    time.sleep(no)

t1 = threading.Thread(target=task1,args=(6,))
t2 = threading.Thread(target=task1,args=(3,))
t3 = threading.Thread(target=task1,args=(1,))

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()
print('Complet the Task')