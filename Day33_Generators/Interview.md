## Part 3 — Generator Interview Questions (Short & Easy Answers) 

> Note: The uploaded Day 33 file does not contain OOP interview questions. It contains 16 Generator interview questions. Below are short and easy-to-remember answers to those original questions.

### Q1. What is a Generator in Python?
**Answer:** A generator is a function that produces values one at a time.

### Q2. What is the difference between a normal function and a generator function?
**Answer:** A normal function usually returns a value using return; a generator produces values one by one using yield.

### Q3. What is the purpose of the yield keyword?
**Answer:** yield returns a value and pauses the function so it can continue later.

### Q4. What is the difference between return and yield?
**Answer:** return ends the function; yield pauses the function.

### Q5. What does the next() function do?
**Answer:** next() returns the next item from a generator or iterator.

### Q6. What is a generator object?
**Answer:** A generator object is created when we call a generator function.

### Q7. What is an iterator?
**Answer:** An iterator is an object that provides one value at a time.

### Q8. What is the difference between an iterable and an iterator?
**Answer:** An iterable can be looped over; an iterator provides values using next().

### Q9. What is lazy evaluation?
**Answer:** Lazy evaluation means calculating a value only when it is needed.

### Q10. How do generators help save memory?
**Answer:** Generators do not store all values at once; they produce values one by one.

### Q11. What is a generator expression?
**Answer:** A generator expression is a short way to create a generator using parentheses ().

### Q12. What is the difference between a list comprehension and a generator expression?
**Answer:** A list comprehension creates the entire list; a generator expression produces values only when needed.

### Q13. What is StopIteration?
Answer: StopIteration occurs when an iterator or generator has no more values to provide.

### Q14. Can a generator be reused after it is exhausted?
**Answer:** No. We must call the generator function again to create a new generator object.

### Q15. What happens to a generator's state after yield?
**Answer:** The generator remembers its current position and local state, then continues from there when requested.

### Q16. When should you use generators in real-world applications?
**Answer:** Use generators for large files, big datasets, streaming data, or processing values one at a time.