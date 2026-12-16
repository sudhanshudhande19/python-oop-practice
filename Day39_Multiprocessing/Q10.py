# Q10. Communicate Using Queue

# Concept: Inter-process communication

# Requirements:

    # Create a multiprocessing queue.
    # Send a message from a child process.
    # Receive the message in the main process.
    # Display the received message.

# Steps to Solve:

    # Create a function that accepts a queue.
    # Use put() inside the child process.
    # Create a queue in the main process.
    # Pass the queue to the child process.
    # Start the process.
    # Receive the message using get().
    # Join the child process.

#---------------------------------------------------------------------


import multiprocessing

def task(queue):
    queue.put("task is Process....")


if __name__ == "__main__":
    queue = multiprocessing.Queue()

    p1 = multiprocessing.Process(target=task,args=(queue,))

    p1.start()

    mm = queue.get()

    p1.join()

    print(mm)