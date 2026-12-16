# Q7. Calculate Squares Using Multiple Processes

# Concept: Arguments and mathematical operations

# Requirements:

    # Create a function that accepts a number.
    # Calculate its square.
    # Create separate processes for different numbers.
    # Display the results.

# Steps to Solve:

    # Create a function that accepts a number.
    # Calculate the square inside the function.
    # Create a list of numbers.
    # Create a process for each number.
    # Pass the number using args.
    # Start all processes.
    # Join all processes.

#---------------------------------------------------------------------------------

import multiprocessing 

def task(no):
    for i in no:
        print(f'Square {i} = {i * i}')

if __name__ =="__main__":
    p1 = multiprocessing.Process(target=task,args=([2,3,4,5],))

    p1.start()
    p1.join()