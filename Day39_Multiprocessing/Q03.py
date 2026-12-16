# Q3. Create Two Processes

# Concept: Multiple processes

# Requirements:

    # Create two different functions.
    # Create two child processes.
    # Start both processes.
    # Wait for both to complete.

# Steps to Solve:

    # Create two functions.
    # Create two process objects.
    # Start both processes.
    # Call join() on both.
    # Display a final message.

#--------------------------------------------------------------------


import multiprocessing 

def task1():
    print('This is 1 Task')

def task2():
    print('This is 2 Task')

if __name__ == "__main__":
    p1 = multiprocessing.Process(target=task1)
    p2 = multiprocessing.Process(target=task2)

    p1.start()
    p2.start()

    p1.join()
    p2.join()