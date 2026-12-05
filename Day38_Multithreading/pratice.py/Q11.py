# Q11. Multithreaded Download Simulation

# Concept: Threads, arguments, and concurrent execution

# Requirements:

    # Create a download function.
    # Accept a file name and download duration.
    # Simulate downloading using a delay.
    # Create at least four download threads.
    # Display download progress messages.
    # Display a completion message for each file.
    # Wait until all downloads finish.

# Steps to Solve:

    # Create a function with file name and duration parameters.
    # Display a download-start message.
    # Simulate the download using time.sleep().
    # Display a download-completed message.
    # Create at least four thread objects.
    # Pass arguments using args.
    # Start all threads.
    # Join all threads.
    # Display a final download summary.

#-----------------------------------------------------------------------------------------

import threading
import time

def download_file(file_name, duration):
    print(f"Downloading {file_name}...")
    time.sleep(duration)
    print(f"{file_name} Download Completed!")

t1 = threading.Thread(target=download_file, args=("Main.py", 5))
t2 = threading.Thread(target=download_file, args=("Project.py", 3))
t3 = threading.Thread(target=download_file, args=("Image.png", 4))
t4 = threading.Thread(target=download_file, args=("StudentData.csv", 2))

t1.start()
t2.start()
t3.start()
t4.start()

t1.join()
t2.join()
t3.join()
t4.join()

print("All Downloads Completed Successfully!")