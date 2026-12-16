# Q2. Use the join() Method

# Concept: Process synchronization

# Requirements:

    # Create a child process.
    # Add a two-second delay.
    # Wait for the process to finish.
    # Display a final message from the main process.

# Steps to Solve:

    # Import multiprocessing and time.
    # Create a worker function.
    # Add time.sleep(2).
    # Create and start a process.
    # Use join().
    # Display the final message.

#---------------------------------------------------------------------------

import multiprocessing
import time

def worker():
    print('Wait For the Procces to finish')
    time.sleep(2)

if __name__ == "__main__":
    p1 = multiprocessing.Process(target=worker)

    p1.start()
    p1.join()

    print('Process is Complete ')