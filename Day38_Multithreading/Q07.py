# Q7. Create a File Processing Simulation

# Concept: Threading and function arguments

# Requirements:

    # Create a function that accepts a file name.
    # Simulate file processing using a delay.
    # Create three file-processing threads.
    # Display the file name when processing starts and finishes.

# Steps to Solve:

    # Create a function that accepts a file name.
    # Display a starting message.
    # Use time.sleep() to simulate processing.
    # Display a completion message.
    # Create three threads with different file names.
    # Start and join all threads.

#---------------------------------------------------------------------------------------

import threading
import time

def func_file(file_name):
    print(f"Processing Started : {file_name}")
    time.sleep(5)  # Simulate file processing
    print(f"Processing Finished : {file_name}")

t1 = threading.Thread(target=func_file, args=('main.py',))
t2 = threading.Thread(target=func_file, args=('project.py',))
t3 = threading.Thread(target=func_file, args=('image.png',))

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

print("All files processed successfully.")