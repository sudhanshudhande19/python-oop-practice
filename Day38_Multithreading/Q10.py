# Q10. Create a Shared Counter

# Concept: Shared data and locks

# Requirements:

    # Create a shared counter.
    # Create two worker threads.
    # Make each thread increase the counter 1,000 times.
    # Protect counter updates using a lock.
    # Display the final result.

# Steps to Solve:

    # Create a counter variable.
    # Create a threading.Lock() object.
    # Create a function that updates the counter.
    # Use with lock around each update.
    # Create two threads using the same function.
    # Start and join both threads.
    # Check whether the final result is 2,000.
    
#-------------------------------------------------------------------------------------------

import threading

counter = 0

lock = threading.Lock()

def update_counter():
    global counter

    with lock:
        counter += 1

t1 = threading.Thread(target=update_counter)
t2 = threading.Thread(target=update_counter)

t1.start()
t2.start()

t1.join()
t2.join()

print("Final Counter:", counter)