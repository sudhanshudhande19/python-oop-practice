# Q9. Use a Process Pool

# Concept: Pool() and map()

# Requirements:

    # Create a function that calculates the square of a number.
    # Create a list of numbers.
    # Use a process pool.
    # Calculate all squares.
    # Display the results.

# Steps to Solve:

    # Create a square function.
    # Create a list of numbers.
    # Add the main guard.
    # Create a pool using multiprocessing.Pool().
    # Use pool.map() to process the numbers.
    # Store and display the returned results.

#----------------------------------------------------------------------------------

import multiprocessing

def  square(no):
    return no * no

if __name__ == "__main__":

    with multiprocessing.Pool(processes = 3)as pool:
        results = pool.map(square,[1,2,3,4,5])

    print(results)