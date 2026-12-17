<p align="center">
  <img src="banner.svg" alt="Day 39 - Python Multiprocessing by Sudhanshu Dhande" width="100%">
</p>

# 🌟 Day 39 — Understand Multiprocessing Before You Code

Before attempting the practice questions, understand what this topic means in simple words.

### What is a Process?
A **process** is a running instance of a program. For example, when you open a music player, your computer runs it as a process. Each process has its own memory space and resources.

### What is Multiprocessing?
**Multiprocessing** means using more than one process to work on tasks. These processes can run independently and, on a multi-core CPU, may run in parallel.

**Easy example:** Imagine you have four large files to process. One worker can handle each file, so different processes can work on different files at the same time.

### Why Do We Use It?
- It can speed up suitable **CPU-bound** work, such as large calculations and image processing.
- Each process has its own memory space.
- Processes can communicate using tools such as `Queue()`.
- It is useful for splitting a large job into smaller independent tasks.

### Important Terms to Remember
| Term | Simple meaning |
|---|---|
| Process | A running program. |
| `Process()` | Creates a process object. |
| `start()` | Starts the child process. |
| `join()` | Waits for a process to finish. |
| `args` | Passes arguments to the process target. |
| PID | The operating-system ID of a process. |
| `cpu_count()` | Reports the logical CPU count. |
| `Pool()` | Manages a group of worker processes. |
| `map()` | Applies a function to each item in an iterable. |
| `Queue()` | Passes data between processes. |

### Tiny Example
```python
import multiprocessing

def say_hello():
    print("Hello from a child process")

if __name__ == "__main__":
    process = multiprocessing.Process(target=say_hello)
    process.start()
    process.join()
    print("Main process finished")
```

**How to remember:** `Process()` creates, `start()` runs, and `join()` waits.

**When is it useful?** Multiprocessing is especially useful for CPU-heavy tasks. It is not always faster: creating and coordinating processes also takes time, so small tasks may not benefit.

---

# 🐍 Day 39 — Multiprocessing in Python

## 🎯 Learning Objectives

By completing Day 39, I will be able to:

- Understand multiprocessing in Python.
- Understand the difference between a process and a thread.
- Understand single-processing vs multiprocessing.
- Work with Python's `multiprocessing` module.
- Create processes using `Process()`.
- Use `start()` and `join()`.
- Pass arguments to processes.
- Understand process IDs.
- Use `cpu_count()`.
- Understand process pools.
- Use `Pool()` and `map()`.
- Understand inter-process communication.
- Work with `Queue()`.
- Build a Multiprocessing Task Manager.

---

## 1. Introduction to Multiprocessing

**Multiprocessing** is a programming technique in which multiple processes execute tasks independently.

A process is an instance of a running program.

Each process has its own memory space and resources.

Multiprocessing can allow CPU-intensive tasks to run in parallel across multiple CPU cores.

### Real-World Examples

- Large data processing
- Image processing
- Video processing
- Scientific calculations
- Machine learning workloads
- Mathematical computations
- Independent background jobs

### Example

Imagine an application that needs to process four large datasets.

Instead of processing everything in one process, we can distribute the work across multiple processes.

```text
             Main Process
                  |
        -----------------------
        |        |            |
        v        v            v
     Process 1 Process 2  Process 3
        |        |            |
      Data A   Data B       Data C
```

**Important:** Multiprocessing is especially useful for CPU-bound tasks. Creating multiple processes also has overhead, so it is not always faster for small tasks.

---

## 2. Understanding a Process

A **process** is an independent running instance of a program.

Every process has its own memory space.

### Important Points

- A process is an independent execution unit.
- A process has its own memory space.
- A process can create child processes.
- Multiple processes can run on different CPU cores.
- Processes communicate using mechanisms such as queues and pipes.

### Simple Process Structure

```text
             Computer
                 |
          Main Process
                 |
       -------------------
       |        |        |
       v        v        v
    Process 1 Process 2 Process 3
```

---

## 3. Single Processing vs Multiprocessing

### Single Processing

In a single-process program, tasks are handled by one process.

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

### Multiprocessing

In multiprocessing, multiple processes can execute independently and potentially in parallel.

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

| Single Processing | Multiprocessing |
|---|---|
| Uses one process. | Uses multiple processes. |
| Tasks execute within one process. | Tasks can execute in separate processes. |
| Uses one process memory space. | Each process has its own memory space. |
| Simpler to manage. | Requires process coordination. |
| Useful for simple workloads. | Useful for CPU-intensive workloads. |

---

## 4. Understanding the `multiprocessing` Module

Python provides a built-in module called `multiprocessing`.

It helps us create and manage multiple processes.

### Importing the Module

```python
import multiprocessing
```

### Important Functions and Methods

| Function / Method | Purpose |
|---|---|
| `Process()` | Creates a process object. |
| `start()` | Starts a new process. |
| `join()` | Waits for a process to finish. |
| `current_process()` | Returns the current process information. |
| `active_children()` | Returns active child processes. |
| `cpu_count()` | Returns the number of CPU cores/logical CPUs reported by the system. |
| `Pool()` | Creates a pool of worker processes. |
| `Queue()` | Creates a queue for communication between processes. |

---

## 5. Creating Your First Process

We can create a process using `multiprocessing.Process()`.

### Example

```python
import multiprocessing

def task():
    print("Task is running")

if __name__ == "__main__":
    p1 = multiprocessing.Process(target=task)

    p1.start()
    p1.join()

    print("Main process completed")
```

### Explanation

1. Import the `multiprocessing` module.
2. Create a normal function.
3. Create a process using `multiprocessing.Process()`.
4. Pass the function using `target`.
5. Use `start()` to begin the process.
6. Use `join()` to wait for completion.

**Important:** Always use the `if __name__ == "__main__":` guard around process-starting code in beginner multiprocessing scripts. It is particularly important on Windows because child processes start by importing the main module.

---

## 6. Understanding `start()`

The `start()` method starts a new process.

### Example

```python
import multiprocessing

def greet():
    print("Hello from a child process")

if __name__ == "__main__":
    p1 = multiprocessing.Process(target=greet)

    p1.start()
    p1.join()
```

### Important Points

- `start()` launches a new process.
- The target function runs inside that process.
- The main process can continue its execution.
- A process object can only be started once.

---

## 7. Understanding `join()`

The `join()` method makes the calling process wait until the specified child process finishes.

### Example

```python
import multiprocessing
import time

def task():
    time.sleep(2)
    print("Child process completed")

if __name__ == "__main__":
    p1 = multiprocessing.Process(target=task)

    p1.start()
    p1.join()

    print("Main process completed")
```

### Explanation

1. Create a child process.
2. Start the child process.
3. Use `join()` to wait for it.
4. Display the final message after it finishes.

**Remember:** `join()` helps coordinate the order in which the main process continues.

---

## 8. Passing Arguments to Processes

We can pass information to a process using the `args` parameter.

### Example

```python
import multiprocessing

def greet(name):
    print(f"Hello, {name}")

if __name__ == "__main__":
    p1 = multiprocessing.Process(
        target=greet,
        args=("Rahul",)
    )

    p1.start()
    p1.join()
```

### Important Points

- `args` passes positional arguments.
- Arguments are provided as a tuple.
- A one-item tuple requires a trailing comma.
- Process arguments should be serializable when using the spawn start method.

---

## 9. Understanding Process IDs

Every running process has a unique process ID (PID) on the operating system while it exists.

We can inspect the current process using `multiprocessing.current_process()`.

### Example

```python
import multiprocessing
import os

def show_process():
    print("Process Name:", multiprocessing.current_process().name)
    print("Process ID:", os.getpid())

if __name__ == "__main__":
    print("Main Process ID:", os.getpid())

    p1 = multiprocessing.Process(target=show_process)

    p1.start()
    p1.join()
```

### Important Points

- `os.getpid()` returns the current process ID.
- `current_process()` returns information about the current multiprocessing process.
- The main process and child processes have different PIDs.

---

## 10. Understanding `cpu_count()`

The `cpu_count()` function returns the number of logical CPUs reported by the system.

### Example

```python
import multiprocessing

if __name__ == "__main__":
    cores = multiprocessing.cpu_count()

    print("Available CPU count:", cores)
```

### Why Is It Useful?

- Helps estimate available processing capacity.
- Helps decide the number of worker processes.
- Useful when designing CPU-intensive applications.

**Note:** The reported CPU count does not guarantee that every CPU is available to your application.

---

## 11. Understanding Process Pools

A process pool manages a group of worker processes.

Instead of manually creating a separate process for every task, we can use `Pool()`.

### Example

```python
import multiprocessing

def square(number):
    return number * number

if __name__ == "__main__":
    with multiprocessing.Pool(processes=3) as pool:
        results = pool.map(square, [1, 2, 3, 4, 5])

    print(results)
```

### Explanation

1. Create a function that performs a calculation.
2. Create a process pool with three workers.
3. Use `map()` to distribute input values.
4. Collect the returned results.
5. Display the result list.

### Important Points

- `Pool()` manages worker processes.
- `map()` applies a function to each input item.
- Results are returned in input order.
- The pool context manager handles pool cleanup.

---

## 12. Understanding `Queue()`

A queue allows processes to communicate by passing data between them.

Each process has its own memory space, so a normal global variable is not automatically shared between processes.

A multiprocessing queue can be used to exchange information.

### Example

```python
import multiprocessing

def send_message(queue):
    queue.put("Hello from child process")

if __name__ == "__main__":
    queue = multiprocessing.Queue()

    p1 = multiprocessing.Process(
        target=send_message,
        args=(queue,)
    )

    p1.start()

    message = queue.get()

    p1.join()

    print(message)
```

### Explanation

1. Create a multiprocessing queue.
2. Pass the queue to the child process.
3. Use `put()` to send information.
4. Use `get()` to receive information.
5. Display the received message.

### Important Queue Methods

| Method | Purpose |
|---|---|
| `put()` | Adds an item to the queue. |
| `get()` | Retrieves an item from the queue. |
| `empty()` | Checks whether the queue appears empty. |
| `qsize()` | Returns an approximate queue size where supported. |

**Note:** Avoid relying on `empty()` or `qsize()` for synchronization. Their results can change immediately when processes are running.

---

## 13. Threading vs Multiprocessing

Both techniques can execute tasks concurrently, but they work differently.

| Threading | Multiprocessing |
|---|---|
| Uses multiple threads. | Uses multiple processes. |
| Threads share process memory. | Processes have separate memory spaces. |
| Lower creation overhead in many cases. | Higher creation and communication overhead. |
| Useful for I/O-bound tasks. | Useful for CPU-bound tasks. |
| Shared data may require locks. | Communication often uses queues or pipes. |
| Subject to the GIL for Python bytecode in standard CPython. | Separate processes can execute Python code on multiple CPU cores. |

### When Should You Use Them?

- Use threading for many I/O-bound tasks.
- Use multiprocessing for suitable CPU-bound tasks.
- Use AsyncIO for asynchronous I/O workflows.

---

# 14. Practice Questions

Solve each question independently. Follow the requirements and steps.

## Level 1 — Basic Practice

### Q1. Create Your First Process

**Concept:** `multiprocessing.Process()`

**Requirements:**

- Import the multiprocessing module.
- Create a normal function.
- Create a child process.
- Start the process.
- Wait for completion.

**Steps to Solve:**

1. Import `multiprocessing`.
2. Create a function called `task`.
3. Display a message inside the function.
4. Add the main guard.
5. Create a process using `Process()`.
6. Start it using `start()`.
7. Wait using `join()`.

### Q2. Use the `join()` Method

**Concept:** Process synchronization

**Requirements:**

- Create a child process.
- Add a two-second delay.
- Wait for the process to finish.
- Display a final message from the main process.

**Steps to Solve:**

1. Import `multiprocessing` and `time`.
2. Create a worker function.
3. Add `time.sleep(2)`.
4. Create and start a process.
5. Use `join()`.
6. Display the final message.

### Q3. Create Two Processes

**Concept:** Multiple processes

**Requirements:**

- Create two different functions.
- Create two child processes.
- Start both processes.
- Wait for both to complete.

**Steps to Solve:**

1. Create two functions.
2. Create two process objects.
3. Start both processes.
4. Call `join()` on both.
5. Display a final message.

### Q4. Pass Arguments to a Process

**Concept:** `args` parameter

**Requirements:**

- Create a function that accepts a name.
- Pass a name through the process.
- Display a welcome message.

**Steps to Solve:**

1. Create a function with one parameter.
2. Create a process using the function as its target.
3. Pass the name using `args`.
4. Use a one-item tuple correctly.
5. Start and join the process.

### Q5. Display Process Information

**Concept:** `current_process()` and process ID

**Requirements:**

- Display the main process ID.
- Create a child process.
- Display the child process ID.
- Display the process name.

**Steps to Solve:**

1. Import `multiprocessing` and `os`.
2. Display the main process ID using `os.getpid()`.
3. Create a worker function.
4. Display the current process name.
5. Display the worker process ID.
6. Start and join the child process.

---

## Level 2 — Logic Building

### Q6. Run Three Processes

**Concept:** Concurrent process execution

**Requirements:**

- Create three worker functions.
- Give each function a different delay.
- Create three processes.
- Run all three processes.
- Wait for every process to complete.

**Steps to Solve:**

1. Create three functions.
2. Add different `time.sleep()` durations.
3. Create three process objects.
4. Start all processes.
5. Join all processes.
6. Display a completion message.

### Q7. Calculate Squares Using Multiple Processes

**Concept:** Arguments and mathematical operations

**Requirements:**

- Create a function that accepts a number.
- Calculate its square.
- Create separate processes for different numbers.
- Display the results.

**Steps to Solve:**

1. Create a function that accepts a number.
2. Calculate the square inside the function.
3. Create a list of numbers.
4. Create a process for each number.
5. Pass the number using `args`.
6. Start all processes.
7. Join all processes.

**Note:** For this basic exercise, display the results from the child processes. Returning results to the parent process will be covered using queues and pools.

### Q8. Check Available CPU Count

**Concept:** `cpu_count()`

**Requirements:**

- Find the number of logical CPUs.
- Display the result.
- Create a process pool using a suitable worker count.

**Steps to Solve:**

1. Import `multiprocessing`.
2. Use `cpu_count()`.
3. Store the returned value.
4. Display the CPU count.
5. Create a small process pool using the reported count or a smaller value.
6. Close the pool correctly using a context manager.

### Q9. Use a Process Pool

**Concept:** `Pool()` and `map()`

**Requirements:**

- Create a function that calculates the square of a number.
- Create a list of numbers.
- Use a process pool.
- Calculate all squares.
- Display the results.

**Steps to Solve:**

1. Create a square function.
2. Create a list of numbers.
3. Add the main guard.
4. Create a pool using `multiprocessing.Pool()`.
5. Use `pool.map()` to process the numbers.
6. Store and display the returned results.

### Q10. Communicate Using Queue

**Concept:** Inter-process communication

**Requirements:**

- Create a multiprocessing queue.
- Send a message from a child process.
- Receive the message in the main process.
- Display the received message.

**Steps to Solve:**

1. Create a function that accepts a queue.
2. Use `put()` inside the child process.
3. Create a queue in the main process.
4. Pass the queue to the child process.
5. Start the process.
6. Receive the message using `get()`.
7. Join the child process.

---

## Level 3 — Practical Problems

### Q11. Multiprocessing Data Processing

**Concept:** CPU-intensive task simulation

**Requirements:**

- Create a list of numbers.
- Divide the work into smaller groups.
- Process each group in a separate process.
- Calculate the sum of squares for each group.
- Collect the results in the main process.
- Display the final total.

**Steps to Solve:**

1. Create a list of numbers.
2. Divide the list into smaller groups.
3. Create a worker function that accepts one group and a queue.
4. Calculate the sum of squares inside the worker function.
5. Put the result into the queue.
6. Create one process for each group.
7. Start all processes.
8. Collect each result from the queue.
9. Join all processes.
10. Calculate and display the final total.

### Q12. Multiprocessing File Processing Simulation

**Concept:** Processes and task distribution

**Requirements:**

- Create multiple file names.
- Simulate processing each file.
- Use separate processes for the tasks.
- Display the file name and process ID.
- Collect completion information.
- Display a final summary.

**Steps to Solve:**

1. Create a list of file names.
2. Create a worker function that accepts a file name and a queue.
3. Display the file name and process ID.
4. Simulate processing with a short delay.
5. Put completion information into the queue.
6. Create one process per file.
7. Start all processes.
8. Collect completion messages.
9. Join all processes.
10. Display the final summary.

**Note:** This is a simulation. Actual file reading and writing are not required.

---

# 15. Main Challenge — Multiprocessing Task Manager

**Project Name:** Multiprocessing Task Manager

Build a command-line application that distributes tasks among multiple processes.

## Required Features

1. Display an application welcome message.
2. Create multiple computational tasks.
3. Assign a name to each task.
4. Divide large data into smaller groups.
5. Execute tasks using separate processes.
6. Display process IDs.
7. Display task start and completion messages.
8. Use a process pool for batch calculations.
9. Collect results using a queue or pool results.
10. Display total processing results.
11. Display CPU count.
12. Handle invalid task information.

## Suggested Menu

```text
=====================================
       MULTIPROCESSING TASK MANAGER
=====================================

1. Add Task
2. View Tasks
3. Run Processes
4. Calculate Squares Using Pool
5. View CPU Count
6. View Task Summary
7. Exit

Enter your choice:
```

## Project Requirements

- Use the `multiprocessing` module.
- Use `Process()`.
- Use `start()`.
- Use `join()`.
- Use `args` to pass task information.
- Use `current_process()`.
- Use `cpu_count()`.
- Use `Pool()`.
- Use `map()`.
- Use `Queue()` for communication.
- Use functions.
- Use loops and conditional statements.
- Validate user input.
- Use the main guard.
- Keep the code organized.

## Suggested Project Structure

```text
Day39_Multiprocessing/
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
    └── multiprocessing_task_manager.py
```

---

# 16. Debugging Practice

Find and fix the errors in these examples.

### Debugging Q1

```python
import multiprocessing

def task():
    print("Task running")

p1 = multiprocessing.Process(target=task)

p1.start()
p1.join()
```

**Task:** Identify why this script may repeatedly start child processes on Windows. Add the correct main guard.

### Debugging Q2

```python
import multiprocessing

def greet(name):
    print("Hello", name)

if __name__ == "__main__":
    p1 = multiprocessing.Process(
        target=greet,
        args=("Rahul")
    )

    p1.start()
    p1.join()
```

**Task:** Correct the `args` value so the name is passed as a one-item tuple.

### Debugging Q3

```python
import multiprocessing

def task():
    print("Child process running")

if __name__ == "__main__":
    p1 = multiprocessing.Process(target=task)

    p1.join()
```

**Task:** Identify why `join()` is called before starting the process. Correct the order.

### Debugging Q4

```python
import multiprocessing

def square(number):
    return number * number

if __name__ == "__main__":
    with multiprocessing.Pool(2) as pool:
        results = pool.map(square, 5)

    print(results)
```

**Task:** Identify why `pool.map()` needs an iterable instead of a single integer. Correct the input.

### Debugging Q5

```python
import multiprocessing

def send_data(queue):
    queue.put("Task completed")

if __name__ == "__main__":
    queue = multiprocessing.Queue()

    p1 = multiprocessing.Process(
        target=send_data,
        args=(queue,)
    )

    p1.start()
    p1.join()

    print(queue.get())
```

**Task:** Examine the order of operations. Explain why collecting the queue result before joining the process can be useful when the child process sends data, and identify why the queue should be consumed correctly.

---

## 🎤 Part 3 — Multiprocessing Interview Questions (20)

> Note: The uploaded Day 39 file contains 20 Multiprocessing interview questions, not OOP interview questions. Short answers are added to the actual questions below.

**Q1. What is multiprocessing?**

**Answer:** Multiprocessing runs tasks in multiple independent processes.

**Q2. What is a process?**

**Answer:** A process is an instance of a running program.

**Q3. What is the difference between a process and a thread?**

**Answer:** A process has its own memory; threads share the memory of their process.

**Q4. What is the purpose of Python's `multiprocessing` module?**

**Answer:** It helps create and manage multiple processes in Python.

**Q5. How do you create a process in Python?**

**Answer:** Use `multiprocessing.Process(target=function)`.

**Q6. What does `start()` do?**

**Answer:** `start()` launches the child process.

**Q7. What does `join()` do?**

**Answer:** `join()` waits for the child process to finish.

**Q8. Why is the `if __name__ == "__main__":` guard important?**

**Answer:** It prevents child processes from repeatedly importing and rerunning the main program, especially with the spawn method.

**Q9. How can you pass arguments to a process?**

**Answer:** Pass positional arguments using the `args` tuple.

**Q10. What is a process ID?**

**Answer:** A process ID (PID) is an operating-system identifier for a process.

**Q11. What does `os.getpid()` return?**

**Answer:** It returns the current process's operating-system ID.

**Q12. What does `multiprocessing.cpu_count()` do?**

**Answer:** It reports the number of logical CPUs available to Python's system query.

**Q13. What is a process pool?**

**Answer:** A process pool is a group of worker processes managed together.

**Q14. What is the purpose of `Pool.map()`?**

**Answer:** `Pool.map()` applies a function to each item in an iterable and returns results in input order.

**Q15. What is inter-process communication?**

**Answer:** Inter-process communication (IPC) is the way processes exchange data.

**Q16. What is the purpose of `multiprocessing.Queue()`?**

**Answer:** `multiprocessing.Queue()` lets processes safely pass items to one another.

**Q17. Why do processes have separate memory spaces?**

**Answer:** Separate memory spaces help isolate processes from one another.

**Q18. What is the difference between threading and multiprocessing?**

**Answer:** Threading uses threads in one process; multiprocessing uses separate processes with separate memory.

**Q19. Why is multiprocessing useful for CPU-bound tasks?**

**Answer:** It can run CPU-heavy work across multiple CPU cores.

**Q20. Is multiprocessing always faster than single-process execution?**

**Answer:** No. Process startup and communication have overhead, so small tasks may be slower.

---

# 18. Day 39 Completion Checklist

- [ ] Understand multiprocessing.
- [ ] Understand processes and process memory.
- [ ] Understand single processing vs multiprocessing.
- [ ] Import and use the `multiprocessing` module.
- [ ] Create processes using `Process()`.
- [ ] Practice `start()`.
- [ ] Practice `join()`.
- [ ] Pass arguments using `args`.
- [ ] Understand process IDs.
- [ ] Practice `current_process()`.
- [ ] Practice `cpu_count()`.
- [ ] Understand `Pool()` and `map()`.
- [ ] Understand `Queue()`.
- [ ] Understand inter-process communication.
- [ ] Use the main guard correctly.
- [ ] Complete 12 practice questions.
- [ ] Solve 5 debugging questions.
- [ ] Build Multiprocessing Task Manager.
- [ ] Answer interview questions.
- [ ] Push the work to GitHub.

---

# 19. GitHub Commit

```bash
git add .
git commit -m "Complete Day 39 Python Multiprocessing Practice"
git push
```

---

# 🎯 Final Goal

After completing Day 39, I should be able to create multiple processes, distribute tasks, use process pools, exchange information through queues, and build a basic Multiprocessing Task Manager independently.

> First understand processes and memory separation. Then learn how to distribute work and collect results safely.

**Day 39 Complete — Multiprocessing in Python.**