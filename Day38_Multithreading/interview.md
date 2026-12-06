# 16. Part 3 — Multithreading Interview Questions (Short & Easy Answers)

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
