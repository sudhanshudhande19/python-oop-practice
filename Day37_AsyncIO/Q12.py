# Q12. Student Result Processing Simulation

# Concept: Multiple asynchronous operations

# Requirements:

    # Create tasks for three students.
    # Simulate fetching each student's result.
    # Give each student a different waiting time.
    # Display the student name and marks.
    # Run all result tasks concurrently.

# Steps to Solve:

    # Create an async function that accepts a student name, marks, and duration.
    # Display a message when result fetching starts.
    # Use await asyncio.sleep() to simulate waiting.
    # Display the student's marks.
    # Create three student result operations.
    # Run them concurrently using asyncio.gather().
    # Display a message when all results are processed.


#-----------------------------------------------------------------------------------------------------------------



import asyncio

async def fetch_result(student_name, marks, duration):
    print(f"Fetching result for {student_name}...")

    await asyncio.sleep(duration)

    print(f"{student_name} scored {marks} marks.")


async def main():
    # Creating student result tasks
    student1 = fetch_result("Rahul", 85, 2)
    student2 = fetch_result("Priya", 92, 4)
    student3 = fetch_result("Amit", 78, 3)

    # Running all tasks concurrently
    await asyncio.gather(student1, student2, student3)

    print("\nAll student results have been processed.")


asyncio.run(main())