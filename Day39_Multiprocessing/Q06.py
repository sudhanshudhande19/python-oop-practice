# Q6. Run Three Processes

# Concept: Concurrent process execution

# Requirements:

    # Create three worker functions.
    # Give each function a different delay.
    # Create three processes.
    # Run all three processes.
    # Wait for every process to complete.

# Steps to Solve:

    # Create three functions.
    # Add different time.sleep() durations.
    # Create three process objects.
    # Start all processes.
    # Join all processes.
    # Display a completion message.

#-----------------------------------------------------------------------------

import multiprocessing 
import time

def task1():
    print('Start the 1 task')
    time.sleep(3)

def task2():
    print('Start the 2 task')
    time.sleep(6)


def task3():
    print('Start the 3 task')
    time.sleep(9)

if __name__ == "__main__":

    p1 = multiprocessing.Process(target=task1)
    p2 = multiprocessing.Process(target=task2)
    p3 = multiprocessing.Process(target=task3)

    p1.start()
    p2.start()
    p3.start()

    p1.join()
    p2.join()
    p3.join()

    print('End the All Task ')