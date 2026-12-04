# Q9. Check Thread Status

# Concept: is_alive()

# Requirements:

    # Create a worker thread.
    # Check whether it is running.
    # Wait for it to finish.
    # Check its status again.

# Steps to Solve:

    # Create a worker function.
    # Add a delay inside it.
    # Create a thread.
    # Start the thread.
    # Use is_alive() to check its status.
    # Join the thread.
    # Check the status again.

#-------------------------------------------------------------------

import threading
import time

def worker(name):
    print(f"My College Name is {name}")
    time.sleep(3)
    print("Worker Finished")

t1 = threading.Thread(target=worker, args=("KCEM",))

# Before start
print("Before Start:", t1.is_alive())

# Start thread
t1.start()

# Check while running
print("While Running:", t1.is_alive())

# Wait for completion
t1.join()

# Check after completion
print("After Completion:", t1.is_alive())