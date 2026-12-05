# Q12. Multithreaded Student Data Processing

# Concept: Threading and shared information

# Requirements:

    # Create student records.
    # Process each student's information in a separate thread.
    # Calculate the student's result.
    # Store processed results in a shared list.
    # Protect shared-list updates using a lock.
    # Display all processed results after the threads finish.

# Steps to Solve:

    # Create a list of student records.
    # Create a function that accepts one student record.
    # Calculate whether the student passed or failed.
    # Create a shared result list.
    # Create a lock for shared-list updates.
    # Append results while holding the lock.
    # Create one thread per student.
    # Start and join all threads.
    # Display the final result list.

#---------------------------------------------------------------------------------

import threading

# Shared result list
results = []

# Lock for thread-safe updates
lock = threading.Lock()

# Student records
students = [
    ("Rahul", 75),
    ("Priya", 45),
    ("Amit", 85),
    ("Neha", 30),
    ("Karan", 60)
]

def process_student(student):
    name, marks = student

    if marks >= 40:
        result = "Pass"
    else:
        result = "Fail"

    # Update shared list safely
    with lock:
        results.append(f"{name} : {marks} -> {result}")

# Create threads
threads = []

for student in students:
    t = threading.Thread(target=process_student, args=(student,))
    threads.append(t)
    t.start()

# Wait for all threads
for t in threads:
    t.join()

# Display results
print("Student Results:-")
for data in results:
    print(data)