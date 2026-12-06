<p align="center">
  <img src="banner.svg" alt="Day 38 — Multithreading in Python | Sudhanshu Dhande" width="100%">
</p>

# 🐍 Day 38 — Multithreading in Python

## 🎯 Learning Objectives

By completing Day 38, I will be able to:

- Understand multithreading in Python.
- Understand threads and the main thread.
- Understand single-threaded vs multithreaded execution.
- Work with Python's `threading` module.
- Create threads using `Thread()`.
- Use `start()` and `join()`.
- Understand `current_thread()` and `active_count()`.
- Pass arguments to threads.
- Understand race conditions.
- Use locks to protect shared data.
- Build a Multithreaded Task Manager.


## Before You Start — Day 38 Explained Simply

**Multithreading** means using more than one thread inside a single program so that different tasks can make progress concurrently. A **thread** is a path of execution within a process. Think of a process as an application and its threads as workers handling parts of the application's work.

For example, a download manager can use separate threads to handle multiple downloads while the main program remains responsive. Python's built-in `threading` module helps create and manage these threads.

### Key Terms to Understand First

- **Process:** A running instance of a program.
- **Thread:** A smaller execution unit inside a process.
- **Main thread:** The thread in which a Python program starts.
- **Concurrency:** Multiple tasks make progress during overlapping periods.
- **Synchronization:** Coordinating threads so shared work or data is handled safely.
- **Lock:** A tool that helps prevent multiple threads from modifying shared data at the same time.

### Why Do We Use Multithreading?

It is useful when a program spends time waiting for input/output operations, such as file access, network requests, or downloads. In standard CPython, the Global Interpreter Lock (GIL) generally limits threads from executing Python bytecode in parallel, so multithreading does not automatically speed up CPU-heavy calculations.

**Easy way to remember:** One process can have multiple threads; threads can work concurrently, and locks help protect shared data.

---

## 1. Introduction to Multithreading

**Multithreading** is a programming technique in which multiple threads are used within a single process.

A thread is a small unit of execution inside a process.

For example, imagine an application that needs to:

- Download multiple files.
- Process multiple user requests.
- Read multiple files.
- Perform background tasks.
- Wait for network responses.

Instead of handling every task one after another, we can use multiple threads to manage tasks concurrently.

### Real-World Examples

- Web browsers
- Download managers
- Chat applications
- Background file processing
- Network applications
- Desktop applications

### Simple Example

Imagine that you have three tasks:

```text
Task 1: Download File A
Task 2: Download File B
Task 3: Download File C
```

With multithreading, different threads can work on these tasks concurrently.

**Important:** Multithreading is especially useful for I/O-bound work. In standard CPython, the Global Interpreter Lock (GIL) generally limits parallel execution of Python bytecode across threads. Threads are not automatically faster for CPU-heavy Python calculations.

---

## 2. Understanding a Thread

A **thread** is an independent path of execution within a process.

Every Python program starts with a main thread.

We can create additional threads to perform other tasks.

### Example Structure

```text
              Main Process
                   |
             Main Thread
                   |
          -------------------
          |        |        |
       Thread 1 Thread 2 Thread 3
          |        |        |
        Task A   Task B   Task C
```

### Important Points

- A process can contain multiple threads.
- Every Python program starts with a main thread.
- Threads within the same process share memory.
- Threads can execute tasks concurrently.
- Shared data should be protected when necessary.

---

## 3. Single-Threaded vs Multithreaded Execution

### Single-Threaded Execution

In a single-threaded program, one thread handles the tasks.

```text
Start
  |
  v
Task 1
  |
  v
Task 2
  |
  v
Task 3
  |
  v
Finish
```

### Multithreaded Execution

In a multithreaded program, multiple threads can make progress concurrently.

```text
             Start
               |
       -----------------
       |       |       |
       v       v       v
     Task 1  Task 2  Task 3
       |       |       |
       -----------------
               |
               v
             Finish
```

### Difference Between Them

| Single-Threaded | Multithreaded |
|---|---|
| Uses one thread. | Uses multiple threads. |
| Tasks are handled by one execution path. | Tasks can make progress concurrently. |
| Easier to debug. | Requires careful synchronization. |
| Suitable for simple tasks. | Useful for many I/O-bound tasks. |
| No thread coordination needed. | Thread coordination may be needed. |

---

## 4. Understanding the `threading` Module

Python provides a built-in module called `threading` for working with threads.

### Importing the Module

```python
import threading
```

The module provides tools to create, start, manage, and synchronize threads.

### Important Threading Functions and Methods

| Function / Method | Purpose |
|---|---|
| `threading.Thread()` | Creates a thread object. |
| `start()` | Starts a thread. |
| `join()` | Waits for a thread to finish. |
| `threading.current_thread()` | Returns the currently executing thread. |
| `threading.active_count()` | Returns the number of active threads. |
| `threading.Lock()` | Creates a lock for synchronization. |
| `is_alive()` | Checks whether a thread is still running. |

---

## 5. Creating Your First Thread

We can create a thread using `threading.Thread()`.

### Example

```python
import threading

def task():
    print("Task is running")

t1 = threading.Thread(target=task)

t1.start()
```

### Explanation

1. Import the `threading` module.
2. Create a normal function.
3. Create a thread using `threading.Thread()`.
4. Pass the function using `target`.
5. Use `start()` to begin execution.

**Remember:** `target=task` passes the function. Do not write `target=task()` because that would call the function immediately.

---

## 6. Understanding `start()`

The `start()` method starts a new thread.

### Example

```python
import threading

def greet():
    print("Hello from a thread")

t1 = threading.Thread(target=greet)

t1.start()
```

### Important Points

- `start()` creates a separate thread of execution.
- The target function runs in that thread.
- The main thread can continue its work.
- A thread object can only be started once.

---

## 7. Understanding `join()`

The `join()` method makes the calling thread wait until another thread finishes.

### Example

```python
import threading
import time

def task():
    time.sleep(2)
    print("Task completed")

t1 = threading.Thread(target=task)

t1.start()
t1.join()

print("Main program completed")
```

### Explanation

1. Create a thread.
2. Start the thread.
3. Use `join()` to wait for its completion.
4. Display the final message after the thread finishes.

**Remember:** Without `join()`, the main thread does not have to wait at that point for the worker thread to finish.

---

## 8. Creating Multiple Threads

We can create multiple threads for different tasks.

### Example

```python
import threading
import time

def task1():
    time.sleep(2)
    print("Task 1 completed")

def task2():
    time.sleep(3)
    print("Task 2 completed")

t1 = threading.Thread(target=task1)
t2 = threading.Thread(target=task2)

t1.start()
t2.start()

t1.join()
t2.join()

print("All tasks completed")
```

### Explanation

1. Create two functions.
2. Create two thread objects.
3. Start both threads.
4. Wait for both threads using `join()`.
5. Display the final message.

---

## 9. Passing Arguments to Threads

Sometimes we need to pass information to a thread.

We can use the `args` parameter.

### Example

```python
import threading

def greet(name):
    print(f"Hello, {name}")

t1 = threading.Thread(target=greet, args=("Rahul",))

t1.start()
t1.join()
```

### Important Points

- `args` is used to pass positional arguments.
- Arguments are provided as a tuple.
- A single-item tuple requires a trailing comma.

---

## 10. Understanding the Main Thread

The main thread is the thread in which the Python program starts executing.

We can check the current thread using `threading.current_thread()`.

### Example

```python
import threading

def show_thread():
    print("Current thread:", threading.current_thread().name)

t1 = threading.Thread(target=show_thread)

print("Main thread:", threading.current_thread().name)

t1.start()
t1.join()
```

We can also give a custom name to a thread.

```python
t1 = threading.Thread(
    target=show_thread,
    name="DownloadThread"
)
```

---

## 11. Understanding `active_count()`

`threading.active_count()` returns the number of currently active threads.

### Example

```python
import threading

print("Active threads:", threading.active_count())
```

The main thread is normally included in the count.

**Note:** The count can change while threads start and finish.

---

## 12. Understanding Race Conditions

A **race condition** happens when multiple threads access shared data and the final result depends on the timing or order of their operations.

### Example Situation

Imagine two threads updating the same counter.

```text
Shared Counter = 0

Thread 1 reads Counter
Thread 2 reads Counter

Thread 1 updates Counter
Thread 2 updates Counter

Expected result may be different
from the actual result.
```

This can cause incorrect results when shared data is not properly synchronized.

### How to Avoid Race Conditions

- Use locks.
- Avoid unnecessary shared variables.
- Keep critical sections small.
- Use thread-safe data structures when appropriate.

---

## 13. Understanding Locks

A lock helps control access to shared resources.

Python provides `threading.Lock()`.

### Example

```python
import threading

counter = 0
lock = threading.Lock()

def update_counter():
    global counter

    with lock:
        counter += 1

t1 = threading.Thread(target=update_counter)
t2 = threading.Thread(target=update_counter)

t1.start()
t2.start()

t1.join()
t2.join()

print("Final Counter:", counter)
```

### Explanation

1. Create a shared counter.
2. Create a lock.
3. Use `with lock` around the shared-data update.
4. Start both threads.
5. Wait for both threads.
6. Display the final counter.

**Remember:** Only one thread can hold the same lock at a time.

---

# 14. Practice Questions

Solve each question independently. Follow the requirements and steps.

## Level 1 — Basic Practice

### Q1. Create Your First Thread

**Concept:** `threading.Thread()`

**Requirements:**

- Import the `threading` module.
- Create a normal function.
- Create a thread for that function.
- Start the thread.
- Display a message from the main program.

**Steps to Solve:**

1. Import `threading`.
2. Create a function called `task`.
3. Display a message inside the function.
4. Create a thread using `threading.Thread()`.
5. Start the thread using `start()`.
6. Observe the output.

### Q2. Use the `join()` Method

**Concept:** Thread synchronization

**Requirements:**

- Create one worker thread.
- Add a two-second delay.
- Wait for the thread to finish.
- Display a final message.

**Steps to Solve:**

1. Import `threading` and `time`.
2. Create a worker function.
3. Add `time.sleep(2)`.
4. Create and start a thread.
5. Use `join()`.
6. Display a message after the thread completes.

### Q3. Create Two Threads

**Concept:** Multiple threads

**Requirements:**

- Create two different functions.
- Create one thread for each function.
- Start both threads.
- Wait for both threads to complete.

**Steps to Solve:**

1. Create two functions.
2. Create two thread objects.
3. Start both threads.
4. Call `join()` on both.
5. Display a final message.

### Q4. Pass Arguments to a Thread

**Concept:** `args` parameter

**Requirements:**

- Create a function that accepts a name.
- Pass a name to the function through a thread.
- Display a welcome message.

**Steps to Solve:**

1. Create a function with one parameter.
2. Create a thread with the function as its target.
3. Pass the name using `args`.
4. Remember the comma in a one-item tuple.
5. Start and join the thread.

### Q5. Display Thread Names

**Concept:** `current_thread()`

**Requirements:**

- Display the main thread name.
- Create a worker thread.
- Display the worker thread name.
- Use a custom thread name.

**Steps to Solve:**

1. Import `threading`.
2. Display `threading.current_thread().name` in the main program.
3. Create a worker function.
4. Display the current thread name inside the function.
5. Create a named thread.
6. Start and join the thread.

---

## Level 2 — Logic Building

### Q6. Run Three Threads

**Concept:** Concurrent execution

**Requirements:**

- Create three different worker functions.
- Give each function a different delay.
- Run all three using separate threads.
- Wait for every thread to complete.

**Steps to Solve:**

1. Create three functions.
2. Add different `time.sleep()` durations.
3. Create three thread objects.
4. Start all threads.
5. Join all threads.
6. Display a completion message.

### Q7. Create a File Processing Simulation

**Concept:** Threading and function arguments

**Requirements:**

- Create a function that accepts a file name.
- Simulate file processing using a delay.
- Create three file-processing threads.
- Display the file name when processing starts and finishes.

**Steps to Solve:**

1. Create a function that accepts a file name.
2. Display a starting message.
3. Use `time.sleep()` to simulate processing.
4. Display a completion message.
5. Create three threads with different file names.
6. Start and join all threads.

**Note:** This question simulates file processing. Actual file reading and writing are not required.

### Q8. Count Active Threads

**Concept:** `active_count()`

**Requirements:**

- Display the number of active threads.
- Create two worker threads.
- Add a delay inside each worker.
- Display the active thread count while they are running.
- Display the count after completion.

**Steps to Solve:**

1. Import `threading` and `time`.
2. Create a worker function with a delay.
3. Create two threads.
4. Start both threads.
5. Display `threading.active_count()`.
6. Join both threads.
7. Display the count again.

### Q9. Check Thread Status

**Concept:** `is_alive()`

**Requirements:**

- Create a worker thread.
- Check whether it is running.
- Wait for it to finish.
- Check its status again.

**Steps to Solve:**

1. Create a worker function.
2. Add a delay inside it.
3. Create a thread.
4. Start the thread.
5. Use `is_alive()` to check its status.
6. Join the thread.
7. Check the status again.

### Q10. Create a Shared Counter

**Concept:** Shared data and locks

**Requirements:**

- Create a shared counter.
- Create two worker threads.
- Make each thread increase the counter 1,000 times.
- Protect counter updates using a lock.
- Display the final result.

**Steps to Solve:**

1. Create a counter variable.
2. Create a `threading.Lock()` object.
3. Create a function that updates the counter.
4. Use `with lock` around each update.
5. Create two threads using the same function.
6. Start and join both threads.
7. Check whether the final result is 2,000.

---

## Level 3 — Practical Problems

### Q11. Multithreaded Download Simulation

**Concept:** Threads, arguments, and concurrent execution

**Requirements:**

- Create a download function.
- Accept a file name and download duration.
- Simulate downloading using a delay.
- Create at least four download threads.
- Display download progress messages.
- Display a completion message for each file.
- Wait until all downloads finish.

**Steps to Solve:**

1. Create a function with file name and duration parameters.
2. Display a download-start message.
3. Simulate the download using `time.sleep()`.
4. Display a download-completed message.
5. Create at least four thread objects.
6. Pass arguments using `args`.
7. Start all threads.
8. Join all threads.
9. Display a final download summary.

**Note:** This is a download simulation, not an actual internet download.

### Q12. Multithreaded Student Data Processing

**Concept:** Threading and shared information

**Requirements:**

- Create student records.
- Process each student's information in a separate thread.
- Calculate the student's result.
- Store processed results in a shared list.
- Protect shared-list updates using a lock.
- Display all processed results after the threads finish.

**Steps to Solve:**

1. Create a list of student records.
2. Create a function that accepts one student record.
3. Calculate whether the student passed or failed.
4. Create a shared result list.
5. Create a lock for shared-list updates.
6. Append results while holding the lock.
7. Create one thread per student.
8. Start and join all threads.
9. Display the final result list.

---

# 15. Main Challenge — Multithreaded Task Manager

**Project Name:** Multithreaded Task Manager

Build a command-line application that executes multiple tasks using threads.

## Required Features

1. Display an application welcome message.
2. Create multiple tasks.
3. Assign a name to each task.
4. Assign a duration to each task.
5. Execute tasks using separate threads.
6. Display when each task starts.
7. Display when each task finishes.
8. Show active thread count.
9. Check thread status.
10. Wait for all threads to finish.
11. Display a final task summary.
12. Handle invalid task information.

## Suggested Menu

```text
=====================================
      MULTITHREADED TASK MANAGER
=====================================

1. Add Task
2. View Tasks
3. Run All Tasks
4. View Active Threads
5. View Task Summary
6. Exit

Enter your choice:
```

## Project Requirements

- Use the `threading` module.
- Use `threading.Thread()`.
- Use `start()`.
- Use `join()`.
- Use `args` to pass task information.
- Use `current_thread()`.
- Use `active_count()`.
- Use `is_alive()`.
- Use `Lock()` where shared data is updated.
- Use functions.
- Use loops and conditional statements.
- Validate user input.
- Handle invalid input.
- Keep the code organized.

## Suggested Project Structure

```text
Day38_Multithreading/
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
    └── multithreaded_task_manager.py
```

---

# 16. Debugging Practice

Find and fix the errors in these examples.

### Debugging Q1

```python
import threading

def task():
    print("Task running")

t1 = threading.Thread(target=task())

t1.start()
```

**Task:** Identify why the function is called immediately instead of being passed as the thread target. Correct the target argument.

### Debugging Q2

```python
import threading

def task():
    print("Task completed")

t1 = threading.Thread(target=task)

t1.join()
```

**Task:** Identify why the thread has not been started before calling `join()`. Correct the execution order.

### Debugging Q3

```python
import threading

def greet(name):
    print("Hello", name)

t1 = threading.Thread(target=greet, args=("Rahul"))

t1.start()
t1.join()
```

**Task:** Correct the `args` value so that the name is passed as a one-item tuple.

### Debugging Q4

```python
import threading

counter = 0
lock = threading.Lock()

def update():
    global counter

    with lock:
        counter += 1

t1 = threading.Thread(target=update)
t2 = threading.Thread(target=update)

t1.start()
t2.start()

print("Counter:", counter)
```

**Task:** Identify why the counter may be printed before both threads finish. Add the necessary synchronization.

### Debugging Q5

```python
import threading
import time

def task():
    time.sleep(2)
    print("Task completed")

t1 = threading.Thread(target=task)

t1.start()
t1.start()
```

**Task:** Identify why the same thread object cannot be started twice. Correct the code by creating a separate thread object if another execution is needed.

---

# 17. Part 3 — Multithreading Interview Questions (Short & Easy Answers)

### Q1. What is multithreading?
**Answer:** Multithreading is a technique that uses multiple threads in one process to handle tasks concurrently.

### Q2. What is a thread?
**Answer:** A thread is a small unit of execution inside a process.

### Q3. What is the difference between a process and a thread?
**Answer:** A process is a running program; a thread is an execution unit inside that process.

### Q4. What is the purpose of Python's `threading` module?
**Answer:** The `threading` module is used to create, manage, and synchronize threads.

### Q5. What is the main thread?
**Answer:** The main thread is the thread in which a Python program starts running.

### Q6. How do you create a thread in Python?
**Answer:** Create a thread using `threading.Thread(target=function)`.

### Q7. What is the purpose of `start()`?
**Answer:** `start()` starts a new thread and runs its target function.

### Q8. What does `join()` do?
**Answer:** `join()` makes the calling thread wait until the specified thread finishes.

### Q9. What is the difference between `start()` and `run()`?
**Answer:** `start()` starts a separate thread; calling `run()` directly executes the method in the current thread.

### Q10. How can you pass arguments to a thread?
**Answer:** Pass positional arguments using the `args` parameter, usually as a tuple.

### Q11. What does `threading.current_thread()` return?
**Answer:** It returns the currently executing thread object.

### Q12. What does `threading.active_count()` do?
**Answer:** It returns the number of currently active threads.

### Q13. What is the purpose of `is_alive()`?
**Answer:** `is_alive()` checks whether a thread is still running.

### Q14. What is a race condition?
**Answer:** A race condition happens when threads access shared data and the result depends on their timing.

### Q15. What is a lock?
**Answer:** A lock controls access to shared data so only one thread can hold that lock at a time.

### Q16. Why is thread synchronization important?
**Answer:** Synchronization helps prevent conflicts and incorrect results when threads share data.

### Q17. What is the difference between concurrency and parallelism?
**Answer:** Concurrency means tasks make progress over overlapping periods; parallelism means tasks run at the same time.

### Q18. What is the Global Interpreter Lock (GIL)?
**Answer:** In standard CPython, the GIL is a lock that generally allows only one thread at a time to execute Python bytecode.

### Q19. Why is multithreading useful for I/O-bound tasks?
**Answer:** Threads can do other work while one thread waits for file, network, or other I/O operations.

### Q20. Is multithreading always faster than single-threaded execution?
**Answer:** No. Thread management has overhead, and multithreading may not speed up CPU-heavy Python code.

---

# 18. Day 38 Completion Checklist

- [ ] Understand multithreading.
- [ ] Understand threads and the main thread.
- [ ] Understand single-threaded vs multithreaded execution.
- [ ] Import and use the `threading` module.
- [ ] Create threads using `Thread()`.
- [ ] Practice `start()`.
- [ ] Practice `join()`.
- [ ] Pass arguments using `args`.
- [ ] Practice `current_thread()`.
- [ ] Practice `active_count()`.
- [ ] Practice `is_alive()`.
- [ ] Understand race conditions.
- [ ] Understand locks and synchronization.
- [ ] Complete 12 practice questions.
- [ ] Solve 5 debugging questions.
- [ ] Build Multithreaded Task Manager.
- [ ] Answer interview questions.
- [ ] Push the work to GitHub.

---

# 19. GitHub Commit

```bash
git add .
git commit -m "Complete Day 38 Python Multithreading Practice"
git push
```

---

# 🎯 Final Goal

After completing Day 38, I should be able to create and manage multiple threads, pass information to threads, synchronize their execution, protect shared data using locks, and build a basic Multithreaded Task Manager independently.

> First understand how a thread works. Then learn to start and manage multiple threads safely.

**Day 38 Complete — Multithreading in Python.**