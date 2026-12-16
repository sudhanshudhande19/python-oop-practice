# Q12. Multiprocessing File Processing Simulation

# Concept: Processes and task distribution

# Requirements:

    # Create multiple file names.
    # Simulate processing each file.
    # Use separate processes for the tasks.
    # Display the file name and process ID.
    # Collect completion information.
    # Display a final summary.

# Steps to Solve:

    # Create a list of file names.
    # Create a worker function that accepts a file name and a queue.
    # Display the file name and process ID.
    # Simulate processing with a short delay.
    # Put completion information into the queue.
    # Create one process per file.
    # Start all processes.
    # Collect completion messages.
    # Join all processes.
    # Display the final summary.

#-----------------------------------------------------------------------------------------

import multiprocessing
import time
import os

def process_file(file_name, queue):
    print(f"Processing {file_name} | PID: {os.getpid()}")

    time.sleep(2)  # Simulate file processing

    queue.put(f"{file_name} processed by PID {os.getpid()}")

if __name__ == "__main__":

    files = [
        "data1.txt",
        "data2.txt",
        "data3.txt",
        "data4.txt"
    ]

    queue = multiprocessing.Queue()
    processes = []

    # Create and start processes
    for file in files:
        p = multiprocessing.Process(
            target=process_file,
            args=(file, queue)
        )
        processes.append(p)
        p.start()

    # Collect completion information
    results = []

    for _ in files:
        results.append(queue.get())

    # Wait for all processes
    for p in processes:
        p.join()

    # Final summary
    print("\nFinal Summary:")
    for result in results:
        print(result)