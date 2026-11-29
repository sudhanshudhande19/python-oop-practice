### Part 3 — Interview Questions (Short & Easy Answers)

1. **What is the purpose of the `time` module in Python?**  
   It provides functions to work with time, delays, and timestamps.
2. **What does `time.sleep()` do?**  
   It pauses the program for a given time.
3. **What unit does `time.sleep()` use?**  
   It uses seconds.
4. **What is the difference between `time.time()` and `time.localtime()`?**  
   `time.time()` gives a timestamp; `time.localtime()` gives readable local date-time parts.
5. **What does `time.strftime()` do?**  
   It formats date and time into a readable string.
6. **How can a `while` loop be used in a reminder application?**  
   It repeats reminders until the stop condition becomes true.
7. **How can you stop an infinite loop?**  
   Use a condition that becomes false or use `break`.
8. **How can you calculate elapsed time?**  
   Subtract the start timestamp from the end timestamp.
9. **What is the purpose of exception handling?**  
   It handles errors safely so the program does not crash unexpectedly.
10. **What is the difference between terminal output and desktop notifications?**  
    Terminal output appears in the console; desktop notifications appear through the operating system.
11. **What is the `plyer` library used for?**  
    It can show desktop notifications from Python.
12. **Why should user input be validated before using it as a time interval?**  
    To reject invalid, zero, or negative values and avoid errors.
13. **How can you repeat reminders after a fixed duration?**  
    Put `time.sleep(interval)` and the reminder message inside a loop.
14. **Why is a counter useful in a reminder application?**  
    It tracks how many reminders have been displayed.
15. **How would you organize a reminder application using functions?**  
    Make separate functions for settings, validation, showing reminders, and starting the reminder loop.