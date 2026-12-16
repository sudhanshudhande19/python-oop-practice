# Q8. Check Available CPU Count

# Concept: cpu_count()

# Requirements:

    # Find the number of logical CPUs.
    # Display the result.
    # Create a process pool using a suitable worker count.

# Steps to Solve:

    # Import multiprocessing.
    # Use cpu_count().
    # Store the returned value.
    # Display the CPU count.
    # Create a small process pool using the reported count or a smaller value.
    # Close the pool correctly using a context manager.


# ----------------------------------------------------------------------------------------------------------

import multiprocessing

if __name__ =="__main__":
    cores = multiprocessing.cpu_count()

    print(f'CPU Count = {cores}')