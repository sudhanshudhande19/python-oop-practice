# Q4. Pass Arguments to a Thread

# Concept: args parameter

# Requirements:

    # Create a function that accepts a name.
    # Pass a name to the function through a thread.
    # Display a welcome message.

# Steps to Solve:

    # Create a function with one parameter.
    # Create a thread with the function as its target.
    # Pass the name using args.
    # Remember the comma in a one-item tuple.
    # Start and join the thread.

#--------------------------------------------------------------------------------------------

import threading


def task(name):

    print(f'Welcome {name}')

t1 = threading.Thread(target=task,args=('sudhanshu',))

t1.start()
t1.join()