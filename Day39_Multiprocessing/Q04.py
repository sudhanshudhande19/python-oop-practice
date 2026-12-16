# Q4. Pass Arguments to a Process

    # Concept: args parameter
    # Requirements:
    # Create a function that accepts a name.
    # Pass a name through the process.
    # Display a welcome message.

# Steps to Solve:

    # Create a function with one parameter.
    # Create a process using the function as its target.
    # Pass the name using args.
    # Use a one-item tuple correctly.
    # Start and join the process.

#-------------------------------------------------------------------------------

import multiprocessing

def task(name):
    print(f'My Name is {name}')

if __name__ == "__main__":
    p1 = multiprocessing.Process(target=task,args=('Sudhanshu',))

    p1.start()
    p1.join()

    print('Thank You')