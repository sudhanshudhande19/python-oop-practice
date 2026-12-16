# Q11. Multiprocessing Data Processing

# Concept: CPU-intensive task simulation

# Requirements:

    # Create a list of numbers.
    # Divide the work into smaller groups.
    # Process each group in a separate process.
    # Calculate the sum of squares for each group.
    # Collect the results in the main process.
    # Display the final total.

# Steps to Solve:

    # Create a list of numbers.
    # Divide the list into smaller groups.
    # Create a worker function that accepts one group and a queue.
    # Calculate the sum of squares inside the worker function.
    # Put the result into the queue.
    # Create one process for each group.
    # Start all processes.
    # Collect each result from the queue.
    # Join all processes.
    # Calculate and display the final total.

#-------------------------------------------------------------------------------

import multiprocessing 

def worker(group, queue):
    total = 0

    for num in group:
        total += num ** 2

    queue.put(total)

if __name__ == "__main__":
    number = [1,2,3,4,5,6,7,8]

    groups = [
        [1,2,3,4],
        [5,6,7,8]
    ]

    queue = multiprocessing.Queue()
    processes = []

    for group in groups:
        p = multiprocessing.Process(target=worker,args=(group,queue))

        processes.append(p)
        p.start()

    final_total = 0

    for _ in groups:
        final_total += queue.get()

    for p in processes:
        p.join()

    print('Final Total =',final_total)