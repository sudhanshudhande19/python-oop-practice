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
**Answer:** Concurrency means tasks make progress in overlapping periods; parallelism mean