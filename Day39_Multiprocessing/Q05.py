# Q5. Display Process Information

# Concept: current_process() and process ID

# Requirements:

    # Display the main process ID.
    # Create a child process.
    # Display the child process ID.
    # Display the process name.

# Steps to Solve:

    # Import multiprocessing and os.
    # Display the main process ID using os.getpid().
    # Create a worker function.
    # Display the current process name.
    # Display the worker process ID.
    # Start and join the child process.

#-----------------------------------------------------------------------------------

import multiprocessing
import os

def show_process():
    print(f'process Name = {multiprocessing.current_process().name}')
    print(f'Procees ID = {os.getpid()}')


if __name__ == "__main__":
    print("Main Process ID:", os.getpid())

    p1 = multiprocessing.Process(target=show_process)
   
    p1.start()
    p1.join()
