# Q8. Count Active Threads

# Concept: active_count()

# Requirements:

    # Display the number of active threads.
    # Create two worker threads.
    # Add a delay inside each worker.
    # Display the active thread count while they are running.
    # Display the count after completion.

# Steps to Solve:

    # Import threading and time.
    # Create a worker function with a delay.
    # Create two threads.
    # Start both threads.
    # Display threading.active_count().
    # Join both threads.
    # Display the count again.

#---------------------------------------------------------------------------------------

import threading
import time

def worker():
    print("Worker thread started")
    time.sleep(5)
    print("Worker thread finished")


t1 = threading.Thread(target=worker)
t2 = threading.Thread(target=worker)


t1.start()
t2.start()

# Display active thread count while threads are running
print("Active Threads:", threading.active_count())


t1.join()
t2.join()

# Display active thread count after completion
print("Active Threads After Completion:", threading.active_count())