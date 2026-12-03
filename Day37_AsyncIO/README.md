![Day 37 — AsyncIO in Python | Sudhanshu Dhande](banner.svg)

# 🐍 Day 37 — AsyncIO in Python

# 📘 Day 37 — AsyncIO in Python: Beginner-Friendly Theory

## What is AsyncIO?

**AsyncIO** is a Python library that helps write asynchronous programs. It allows a program to make progress on other tasks while one task is waiting for an operation, such as an API response, network request, or timer.

In simple words, **AsyncIO helps manage multiple waiting tasks efficiently instead of making the program wait for each task one by one.** It is especially useful for I/O-bound work. It does not automatically make CPU-heavy calculations run in parallel.

### Why do we use AsyncIO?

- To handle multiple API or network requests efficiently.
- To keep applications responsive while waiting for I/O.
- To run multiple asynchronous operations concurrently.
- To avoid wasting time while one operation is waiting for a response.

### Important AsyncIO Terms

| Term | Simple meaning |
|---|---|
| `async` | Defines an asynchronous function. |
| `await` | Waits for an awaitable operation and lets other tasks run. |
| Coroutine | An asynchronous operation created by calling an `async def` function. |
| Event loop | Manages and schedules asynchronous tasks. |
| `asyncio.run()` | Starts and runs a top-level coroutine. |
| `asyncio.sleep()` | Pauses a coroutine without blocking the event loop. |
| `asyncio.gather()` | Runs multiple awaitables concurrently and waits for them to finish. |

### Simple Real-Life Example

Imagine downloading three files. In synchronous execution, the program may wait for each download to finish before starting the next. With asynchronous execution, while one download is waiting for a response, another download can make progress.

### Synchronous vs Asynchronous — Easy to Remember

- **Synchronous:** Tasks generally happen one after another.
- **Asynchronous:** A task can pause while waiting, allowing another task to make progress.
- **Concurrency:** Multiple tasks make progress during overlapping periods; this is not necessarily the same as running at the exact same instant.

### Basic AsyncIO Example

```python
import asyncio

async def greet():
    print("Hello")
    await asyncio.sleep(1)
    print("Welcome to AsyncIO")

asyncio.run(greet())
```

**How it works:** `async def` creates a coroutine function, `await` pauses it during the asynchronous wait, and `asyncio.run()` runs the coroutine.

---


## 🎯 Learning Objectives

By completing Day 37, I will be able to:

- Understand asynchronous programming.
- Understand synchronous vs asynchronous execution.
- Work with Python's `asyncio` module.
- Understand `async` and `await`.
- Understand coroutines.
- Understand the event loop.
- Use `asyncio.run()`.
- Use `asyncio.sleep()`.
- Run multiple asynchronous tasks.
- Use `asyncio.gather()`.
- Build an Async Task Manager application.

---

## 1. Introduction to AsyncIO

**AsyncIO** is a Python library used to write asynchronous programs.

It allows a program to work on another task while waiting for an operation to complete.

For example, imagine an application that needs to:

- Download information.
- Wait for an API response.
- Read data from a network.
- Process multiple user requests.

Instead of waiting for one I/O operation to finish before starting another, asynchronous programming can manage multiple tasks efficiently.

### Real-World Examples

- API requests
- Chat applications
- Web servers
- Network communication
- Database operations
- Multiple file or network operations

**Important:** AsyncIO is especially useful for I/O-bound tasks. It does not automatically make CPU-heavy calculations run in parallel.

---

## 2. Synchronous vs Asynchronous Programming

### Synchronous Programming

In synchronous programming, tasks generally execute one after another.

Example:

```text
Task 1 starts
     |
     v
Task 1 waits for 3 seconds
     |
     v
Task 1 finishes
     |
     v
Task 2 starts
     |
     v
Task 2 finishes
```

### Asynchronous Programming

In asynchronous programming, a task can pause while waiting, allowing other tasks to make progress.

Example:

```text
Task 1 starts
     |
     v
Task 1 waits
     |
     +------> Task 2 starts
     |              |
     |              v
     |          Task 2 waits
     |              |
     v              v
Task 1 resumes   Task 2 resumes
     |              |
     v              v
Task 1 finishes  Task 2 finishes
```

### Difference Between Them

| Synchronous | Asynchronous |
|---|---|
| Tasks usually run one after another. | Tasks can make progress while others wait. |
| A blocking operation holds up the current flow. | An awaited operation can yield control. |
| Simple to understand. | Requires understanding async concepts. |
| Useful for many ordinary programs. | Useful for I/O-bound concurrent work. |

---

## 3. Understanding the `asyncio` Module

Python provides a built-in module called `asyncio`.

It is used to write and manage asynchronous code.

### Importing the Module

```python
import asyncio
```

The module provides functions and tools to create, run, and manage asynchronous tasks.

---

## 4. Understanding `async`

The `async` keyword is used before a function definition to create an asynchronous function.

Such a function is also called a **coroutine function**.

### Example

```python
async def greet():
    print("Hello from AsyncIO")
```

**Important:** Calling `greet()` does not directly execute its body. It creates a coroutine object that needs to be awaited or scheduled.

---

## 5. Understanding `await`

The `await` keyword is used inside an asynchronous function.

It waits for an awaitable operation to complete and allows the event loop to run other tasks in the meantime.

### Example

```python
import asyncio

async def greet():
    print("Hello")
    await asyncio.sleep(2)
    print("Welcome to Python AsyncIO")

asyncio.run(greet())
```

### Explanation

1. Import the `asyncio` module.
2. Create an asynchronous function using `async def`.
3. Display the first message.
4. Use `await asyncio.sleep(2)` to pause the coroutine.
5. Display the next message after the delay.
6. Use `asyncio.run()` to execute the coroutine.

**Remember:** `await` can be used inside an asynchronous function.

---

## 6. Understanding Coroutines

A coroutine is an asynchronous function's execution object.

It can pause at an `await` expression and resume later.

### Example

```python
import asyncio

async def task():
    print("Task started")
    await asyncio.sleep(2)
    print("Task completed")

asyncio.run(task())
```

### Important Points

- Coroutines are created using `async def`.
- Calling an async function creates a coroutine object.
- A coroutine must be awaited or scheduled to run.
- Coroutines can pause and resume.
- They are managed by the event loop.

---

## 7. Understanding the Event Loop

The **event loop** manages asynchronous tasks.

It decides which task can run and which task should wait for an operation to complete.

### Simple Working Flow

```text
Create Coroutines
       |
       v
Start Event Loop
       |
       v
Schedule Tasks
       |
       v
Run Available Tasks
       |
       v
Wait for I/O Operations
       |
       v
Resume Ready Tasks
       |
       v
Complete Tasks
```

### Important Function

`asyncio.run()` creates and manages an event loop for the top-level coroutine and runs it until completion.

For beginner programs, it is generally the easiest way to start an AsyncIO application.

---

## 8. Understanding `asyncio.sleep()`

`asyncio.sleep()` pauses the current coroutine without blocking the event loop.

### Example

```python
import asyncio

async def task():
    print("Task started")
    await asyncio.sleep(3)
    print("Task finished")

asyncio.run(task())
```

**Important Difference:**

| `time.sleep()` | `asyncio.sleep()` |
|---|---|
| Blocks the current thread. | Suspends the current coroutine. |
| Used in normal synchronous code. | Used in asynchronous code. |
| Does not yield control to the event loop. | Allows other async tasks to run. |

---

## 9. Running Multiple Tasks with `asyncio.gather()`

`asyncio.gather()` allows multiple awaitable operations to run concurrently.

### Example

```python
import asyncio

async def task1():
    print("Task 1 started")
    await asyncio.sleep(3)
    print("Task 1 completed")

async def task2():
    print("Task 2 started")
    await asyncio.sleep(2)
    print("Task 2 completed")

async def main():
    await asyncio.gather(task1(), task2())

asyncio.run(main())
```

### Explanation

1. Create two asynchronous functions.
2. Each function waits for a different duration.
3. Create a `main()` coroutine.
4. Use `asyncio.gather()` to run both coroutines concurrently.
5. Wait until both tasks finish.

**Remember:** Both tasks can make progress during each other's waiting time.

---

## 10. Sequential vs Concurrent Execution

Consider two tasks:

- Task A takes 3 seconds.
- Task B takes 2 seconds.

If they run sequentially, the total waiting time is approximately 5 seconds.

If they run concurrently using asynchronous sleep operations, the total waiting time is approximately 3 seconds.

<text color="secondary" size="sm">These are illustrative timings; actual execution time can vary.</text>

### Sequential Flow

```python
async def main():
    await task1()
    await task2()
```

### Concurrent Flow

```python
async def main():
    await asyncio.gather(task1(), task2())
```

**Key Point:** Concurrent execution is useful when tasks spend time waiting for I/O.

---

# 11. Practice Questions

Solve each question independently. Follow the requirements and steps.

## Level 1 — Basic Practice

### Q1. Create Your First Async Function

**Concept:** `async def`

**Requirements:**

- Create an asynchronous function.
- Display a welcome message.
- Execute the coroutine.

**Steps to Solve:**

1. Import the `asyncio` module.
2. Create a function using `async def`.
3. Display a welcome message inside it.
4. Use `asyncio.run()` to execute it.
5. Observe the output.

### Q2. Use `await asyncio.sleep()`

**Concept:** Asynchronous delay

**Requirements:**

- Display a starting message.
- Wait for three seconds asynchronously.
- Display a completion message.

**Steps to Solve:**

1. Import `asyncio`.
2. Create an asynchronous function.
3. Display the starting message.
4. Use `await asyncio.sleep(3)`.
5. Display the completion message.

### Q3. Create Two Coroutines

**Concept:** Coroutines

**Requirements:**

- Create two asynchronous functions.
- Display a different message in each function.
- Execute both functions from a main coroutine.

**Steps to Solve:**

1. Create the first async function.
2. Create the second async function.
3. Create a `main()` async function.
4. Await both functions from `main()`.
5. Run the main coroutine.

### Q4. Create a Three-Second Timer

**Concept:** Async delay and loops

**Requirements:**

- Display numbers from 1 to 3.
- Wait one second between numbers.
- Display a completion message.

**Steps to Solve:**

1. Create an asynchronous function.
2. Use a loop from 1 to 3.
3. Display the current number.
4. Use `await asyncio.sleep(1)`.
5. Display the final message.

### Q5. Understand Sequential Execution

**Concept:** Sequential asynchronous calls

**Requirements:**

- Create two asynchronous tasks.
- Make the first task wait for two seconds.
- Make the second task wait for one second.
- Run them one after another.

**Steps to Solve:**

1. Create two async functions.
2. Add the required asynchronous delays.
3. Create a main coroutine.
4. Await the first task.
5. Await the second task.
6. Observe the execution order and total duration.

---

## Level 2 — Logic Building

### Q6. Run Two Tasks Concurrently

**Concept:** `asyncio.gather()`

**Requirements:**

- Create two asynchronous tasks.
- Give them different waiting times.
- Run both tasks concurrently.
- Display their start and completion messages.

**Steps to Solve:**

1. Create two async functions.
2. Add a different `asyncio.sleep()` duration to each.
3. Create a main coroutine.
4. Use `asyncio.gather()` to run both.
5. Observe how their execution overlaps.

### Q7. Run Three Tasks Concurrently

**Concept:** Multiple coroutines

**Requirements:**

- Create three async tasks.
- Give each task a different name.
- Use different waiting durations.
- Run all three concurrently.

**Steps to Solve:**

1. Create three async functions.
2. Display a starting message in each.
3. Add different asynchronous delays.
4. Use `asyncio.gather()`.
5. Display a final message after all tasks complete.

### Q8. Create a Download Simulation

**Concept:** Async task simulation

**Requirements:**

- Create three simulated download tasks.
- Give each download a different duration.
- Display when each download starts.
- Display when each download finishes.

**Steps to Solve:**

1. Create an async function that accepts a download name and duration.
2. Display a starting message.
3. Wait using `asyncio.sleep()`.
4. Display a completion message.
5. Create three download operations.
6. Run them concurrently using `asyncio.gather()`.

**Note:** This is a simulation. It does not download actual files.

### Q9. Measure Asynchronous Execution Time

**Concept:** `time.perf_counter()`

**Requirements:**

- Measure the time taken by asynchronous tasks.
- Run two tasks concurrently.
- Display the total execution time.

**Steps to Solve:**

1. Import `asyncio` and `time`.
2. Create two asynchronous tasks.
3. Record the starting time using `time.perf_counter()`.
4. Run both tasks using `asyncio.gather()`.
5. Record the ending time.
6. Calculate and display the elapsed time.

### Q10. Handle Errors in an Async Function

**Concept:** Exception handling

**Requirements:**

- Create an async function that can raise an error.
- Handle the error using `try` and `except`.
- Display a useful error message.
- Allow the main program to finish safely.

**Steps to Solve:**

1. Create an async function.
2. Add a condition that raises an exception.
3. Use `try` and `except` inside the function or around its awaited call.
4. Display an appropriate error message.
5. Test both successful and unsuccessful cases.

---

## Level 3 — Practical Problems

### Q11. Async Task Manager

**Concept:** Functions, coroutines, and concurrent execution

**Requirements:**

- Create multiple asynchronous tasks.
- Give each task a name.
- Give each task a different duration.
- Display task start messages.
- Display task completion messages.
- Run tasks concurrently.
- Display a final completion message.

**Steps to Solve:**

1. Create an async function that accepts a task name and duration.
2. Display the task name when it starts.
3. Wait for the given duration.
4. Display the completion message.
5. Create at least four task operations.
6. Use `asyncio.gather()` to run them concurrently.
7. Display a summary after all tasks finish.

### Q12. Student Result Processing Simulation

**Concept:** Multiple asynchronous operations

**Requirements:**

- Create tasks for three students.
- Simulate fetching each student's result.
- Give each student a different waiting time.
- Display the student name and marks.
- Run all result tasks concurrently.

**Steps to Solve:**

1. Create an async function that accepts a student name, marks, and duration.
2. Display a message when result fetching starts.
3. Use `await asyncio.sleep()` to simulate waiting.
4. Display the student's marks.
5. Create three student result operations.
6. Run them concurrently using `asyncio.gather()`.
7. Display a message when all results are processed.

---

# 12. Main Challenge — Async Task Manager

**Project Name:** Async Task Manager

Build a command-line application that manages multiple asynchronous tasks.

## Required Features

1. Display an application welcome message.
2. Create multiple asynchronous tasks.
3. Allow tasks to have different names.
4. Assign a duration to each task.
5. Display when each task starts.
6. Display when each task finishes.
7. Run multiple tasks concurrently.
8. Measure total execution time.
9. Handle invalid task information.
10. Display a final task summary.

## Suggested Menu

```text
=====================================
           ASYNC TASK MANAGER
=====================================

1. Add Task
2. View Tasks
3. Run All Tasks
4. View Execution Summary
5. Exit

Enter your choice:
```

## Project Requirements

- Use the `asyncio` module.
- Use `async def`.
- Use `await`.
- Use `asyncio.run()`.
- Use `asyncio.sleep()`.
- Use `asyncio.gather()`.
- Use functions.
- Use loops and conditional statements.
- Use exception handling.
- Use `time.perf_counter()` for timing.
- Validate task names and durations.
- Keep the code organized.

## Suggested Project Structure

```text
Day37_AsyncIO/
│
├── README.md
├── theory.py
│
├── practice/
│   ├── Q01.py
│   ├── Q02.py
│   ├── ...
│   └── Q12.py
│
└── project/
    └── async_task_manager.py
```

---

# 13. Debugging Practice

Find and fix the errors in these examples.

### Debugging Q1

```python
import asyncio

def greet():
    print("Hello AsyncIO")

asyncio.run(greet())
```

**Task:** Identify why `asyncio.run()` cannot execute this normal function as a coroutine. Correct the function definition.

### Debugging Q2

```python
import asyncio

async def task():
    print("Task started")
    asyncio.sleep(2)
    print("Task completed")

asyncio.run(task())
```

**Task:** Identify why the asynchronous sleep is not being awaited. Correct the statement.

### Debugging Q3

```python
import asyncio

async def task():
    await asyncio.sleep(2)
    print("Task completed")

task()
```

**Task:** Identify why creating a coroutine object alone does not execute it. Run the coroutine correctly.

### Debugging Q4

```python
import asyncio

async def task1():
    await asyncio.sleep(2)
    print("Task 1 completed")

async def task2():
    await asyncio.sleep(1)
    print("Task 2 completed")

async def main():
    await task1()
    asyncio.gather(task2())

asyncio.run(main())
```

**Task:** Identify why the second task is not properly awaited. Correct the code so both tasks complete.

### Debugging Q5

```python
import asyncio

async def main():
    await asyncio.sleep("3")

asyncio.run(main())
```

**Task:** Identify the incorrect argument type passed to `asyncio.sleep()` and correct it.

---

# 14. Interview Questions

1. What is asynchronous programming?
2. What is AsyncIO in Python?
3. What is the purpose of the `asyncio` module?
4. What is the difference between synchronous and asynchronous programming?
5. What does the `async` keyword do?
6. What does the `await` keyword do?
7. What is a coroutine?
8. What is an event loop?
9. What is the purpose of `asyncio.run()`?
10. What does `asyncio.sleep()` do?
11. What is the difference between `time.sleep()` and `asyncio.sleep()`?
12. What is the purpose of `asyncio.gather()`?
13. What is concurrent execution?
14. What is the difference between sequential and concurrent execution?
15. Does AsyncIO automatically run CPU-heavy tasks in parallel?
16. What type of tasks benefit most from AsyncIO?
17. Why must a coroutine be awaited or scheduled?
18. How can exceptions be handled in asynchronous functions?
19. Can multiple coroutines run under one event loop?
20. What is the difference between concurrency and parallelism?


---

# Part 3 — AsyncIO Interview Questions (Short & Easy Answers)

### Q1. What is asynchronous programming?
**Answer:** It allows a program to work on other tasks while waiting for an operation to finish.

### Q2. What is AsyncIO in Python?
**Answer:** AsyncIO is a Python library for writing and managing asynchronous programs.

### Q3. What is the purpose of the `asyncio` module?
**Answer:** It helps create, run, and manage asynchronous tasks and coroutines.

### Q4. What is the difference between synchronous and asynchronous programming?
**Answer:** Synchronous tasks usually run one after another; asynchronous tasks can make progress while others are waiting.

### Q5. What does the `async` keyword do?
**Answer:** `async` defines an asynchronous function, also called a coroutine function.

### Q6. What does the `await` keyword do?
**Answer:** `await` pauses a coroutine until an awaitable operation is ready, allowing other tasks to run.

### Q7. What is a coroutine?
**Answer:** A coroutine is an asynchronous operation created by calling an `async def` function.

### Q8. What is an event loop?
**Answer:** An event loop manages and schedules asynchronous tasks.

### Q9. What is the purpose of `asyncio.run()`?
**Answer:** `asyncio.run()` runs a top-level coroutine until it completes.

### Q10. What does `asyncio.sleep()` do?
**Answer:** It pauses the current coroutine without blocking the event loop.

### Q11. What is the difference between `time.sleep()` and `asyncio.sleep()`?
**Answer:** `time.sleep()` blocks the thread; `asyncio.sleep()` pauses a coroutine and lets other async tasks run.

### Q12. What is the purpose of `asyncio.gather()`?
**Answer:** It runs multiple awaitable operations concurrently and waits for them to finish.

### Q13. What is concurrent execution?
**Answer:** Concurrent execution means multiple tasks can make progress during overlapping periods.

### Q14. What is the difference between sequential and concurrent execution?
**Answer:** Sequential execution runs tasks one after another; concurrent execution overlaps their progress.

### Q15. Does AsyncIO automatically run CPU-heavy tasks in parallel?
**Answer:** No. AsyncIO is mainly useful for I/O-bound tasks and does not automatically parallelize CPU-heavy work.

### Q16. What type of tasks benefit most from AsyncIO?
**Answer:** I/O-bound tasks such as API calls, network requests, and waiting for database responses.

### Q17. Why must a coroutine be awaited or scheduled?
**Answer:** Calling an async function only creates a coroutine object; it must be awaited or scheduled to run.

### Q18. How can exceptions be handled in asynchronous functions?
**Answer:** Use `try` and `except` around the code that may raise an error, including awaited calls.

### Q19. Can multiple coroutines run under one event loop?
**Answer:** Yes. One event loop can manage multiple coroutines and schedule them as they become ready.

### Q20. What is the difference between concurrency and parallelism?
**Answer:** Concurrency means tasks make progress in overlapping periods; parallelism means tasks execute at the same time.


---

# 15. Day 37 Completion Checklist

- [ ] Understand asynchronous programming.
- [ ] Understand synchronous vs asynchronous execution.
- [ ] Import and use `asyncio`.
- [ ] Practice `async def`.
- [ ] Practice `await`.
- [ ] Understand coroutines.
- [ ] Understand the event loop.
- [ ] Practice `asyncio.run()`.
- [ ] Practice `asyncio.sleep()`.
- [ ] Practice `asyncio.gather()`.
- [ ] Understand sequential vs concurrent execution.
- [ ] Complete 12 practice questions.
- [ ] Solve 5 debugging questions.
- [ ] Build Async Task Manager.
- [ ] Answer interview questions.
- [ ] Push the work to GitHub.

---

# 16. GitHub Commit

```bash
git add .
git commit -m "Complete Day 37 Python AsyncIO Practice"
git push
```

---

# 🎯 Final Goal

After completing Day 37, I should be able to understand asynchronous programming, create and manage coroutines, use the event loop, run multiple I/O-style tasks concurrently, and build a basic Async Task Manager independently.

> Understand `async` and `await` first. Then learn how the event loop manages multiple tasks.

**Day 37 Complete — AsyncIO in Python.**