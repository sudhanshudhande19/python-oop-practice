# Q5. Display Thread Names

# Concept: current_thread()

# Requirements:

    # Display the main thread name.
    # Create a worker thread.
    # Display the worker thread name.
    # Use a custom thread name.

# Steps to Solve:

    # Import threading.
    # Display threading.current_thread().name in the main program.
    # Create a worker function.
    # Display the current thread name inside the function.
    # Create a named thread.
    # Start and join the thread.

#----------------------------------------------------------------------------

import threading


def task1(name):
    print(f'1 worker thread Name is {name}')
  

def task2(name):
    print(f'2 worker thread Name is {name}')


t1 = threading.Thread(target=task1,args=('Task1',))
t2 = threading.Thread(target=task1,args=('Task2',))

t1.start()
t2.start()


t1.join()
t2.join()

print('Complet the Task')