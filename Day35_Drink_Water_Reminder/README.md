<p align="center">
  <img src="banner.svg" alt="Day 35 - Drink Water Reminder in Python by Sudhanshu Dhande" width="100%">
</p>

# 🐍 Day 35 — Drink Water Reminder in Python

## 🎯 Learning Objectives

By completing Day 35, I will be able to:

- Understand the logic of a reminder application.
- Work with Python's `time` module.
- Use `time.sleep()` to create time intervals.
- Use loops to repeat reminders.
- Understand how to track elapsed time.
- Display reminder messages.
- Understand desktop notifications.
- Build a Drink Water Reminder application.

---


## 📘 Day 35 — Topic Explanation (Read First)

### What is a Drink Water Reminder?
A **Drink Water Reminder** is a small program that tells a user when it is time to drink water. It waits for a chosen duration, displays a message, and can repeat this process until the selected number of reminders is complete or the user stops the program.

### What will you learn today?
- **Time module:** Python's built-in tools for working with time.
- **`time.sleep(seconds)`:** pauses the program for the given number of seconds.
- **Time interval:** the gap between two reminders, such as 60 seconds (1 minute).
- **Loop:** repeats the reminder without writing the same code again and again.
- **Counter:** keeps track of how many reminders have appeared.
- **Elapsed time:** time passed between a start point and an end point; calculate it by subtracting the start timestamp from the end timestamp.
- **Input validation:** checks that the entered interval is a valid positive number.
- **Desktop notification:** a message shown by the operating system; it is different from text printed in the terminal.

### Simple working example
1. Start the reminder program.
2. Enter an interval, for example 60 seconds.
3. Python waits for that duration using `time.sleep(60)`.
4. The program displays “Time to drink water!” and increases the counter.
5. The loop repeats until the reminder limit is reached or the user exits.

**Remember:** `time.sleep()` means *wait*, a loop means *repeat*, and a counter means *count*. These three ideas form the basic logic of today's project.

---

## 1. Introduction to Drink Water Reminder

A **Drink Water Reminder** is an application that reminds users to drink water after a fixed time interval.

For example:

- Start the application.
- Wait for the selected interval.
- Display a reminder.
- Repeat the reminder after the next interval.
- Stop the application when the user exits.

### Application Flow

```text
Start Application
       |
       v
Set Reminder Interval
       |
       v
Wait for Selected Time
       |
       v
Display Reminder
       |
       v
Repeat Reminder
       |
       v
Stop Application
```

## 2. Understanding the `time` Module

Python provides a built-in module called `time` for working with time-related operations.

### Important Functions

| Function           | Purpose                                          |
| ------------------ | ------------------------------------------------ |
| `time.time()`      | Returns current time in seconds since the epoch  |
| `time.sleep()`     | Pauses program execution                         |
| `time.localtime()` | Returns local time information                   |
| `time.ctime()`     | Converts a timestamp into a readable time string |
| `time.strftime()`  | Formats time into a readable string              |

### Example: Using `time.sleep()`

```python
import time

print("Reminder started")

time.sleep(5)

print("Time to drink water!")
```

**Explanation:**

1. Import the `time` module.
2. Display the starting message.
3. `time.sleep(5)` pauses execution for five seconds.
4. Display the reminder after the pause.

**Remember:** The argument passed to `time.sleep()` is measured in seconds.

## 3. Understanding Time Intervals

A time interval is the duration between two reminder messages.

Examples:

- 5 seconds = 5 seconds.
- 60 seconds = 1 minute.
- 300 seconds = 5 minutes.
- 1800 seconds = 30 minutes.
- 3600 seconds = 1 hour.

For practice, use short intervals. For a real reminder application, use a longer interval.

## 4. Understanding Loops in Reminder Applications

A loop allows the application to repeat reminders automatically.

Example logic:

```text
Start
  |
  v
Wait for interval
  |
  v
Show reminder
  |
  v
Wait again
  |
  v
Show reminder again
```

A `while` loop is useful when reminders need to continue until the user stops the application.

## 5. Tracking Time

The `time.time()` function can help track elapsed time.

For example:

- Record the starting timestamp.
- Record the timestamp after an operation.
- Subtract the starting time from the ending time.
- The difference represents elapsed time in seconds.

This concept is useful when you want to track when the next reminder should appear.

## 6. Understanding Desktop Notifications

A normal Python program can display a reminder in the terminal.

A desktop notification displays a message through the operating system's notification area.

For desktop notifications, you can explore a third-party library such as `plyer`.

**Important:** Desktop notifications require the appropriate library and operating-system support. A terminal reminder and a desktop notification are two different approaches.

## 7. Practice Questions

Solve each question independently. Follow the requirements and steps.

### Level 1 — Basic Practice

#### Q1. Display a Water Reminder

**Concept:** Basic output

**Requirements:**

- Display a welcome message.
- Display a water reminder.
- Display a closing message.

**Steps to Solve:**

1. Create a Python file.
2. Display an application title.
3. Print a message reminding the user to drink water.
4. Display a closing message.

#### Q2. Use `time.sleep()`

**Concept:** Time delay

**Requirements:**

- Display a starting message.
- Wait for five seconds.
- Display a reminder.

**Steps to Solve:**

1. Import the `time` module.
2. Display a starting message.
3. Use `time.sleep(5)`.
4. Display the reminder after the delay.

#### Q3. Create a One-Minute Reminder

**Concept:** Time intervals

**Requirements:**

- Display a reminder after one minute.
- Use the `time` module.

**Steps to Solve:**

1. Import the required module.
2. Display a message that the reminder has started.
3. Wait for 60 seconds.
4. Display the water reminder.
5. Test the program.

#### Q4. Repeat a Reminder Three Times

**Concept:** Loops

**Requirements:**

- Display a water reminder three times.
- Wait five seconds between reminders.

**Steps to Solve:**

1. Create a counter.
2. Use a loop that runs three times.
3. Display the reminder inside the loop.
4. Add a five-second delay between reminders.
5. Stop after the third reminder.

#### Q5. Display Current Time

**Concept:** `time.localtime()` and `time.strftime()`

**Requirements:**

- Display the current local time.
- Format the time in hours, minutes, and seconds.

**Steps to Solve:**

1. Import the `time` module.
2. Get the current local time.
3. Format it using `time.strftime()`.
4. Display the formatted time.

### Level 2 — Logic Building

#### Q6. User-Defined Reminder Interval

**Concept:** User input and time delay

**Requirements:**

- Ask the user to enter a reminder interval in seconds.
- Wait for the entered interval.
- Display the reminder.

**Steps to Solve:**

1. Ask the user to enter the interval.
2. Convert the input into an integer.
3. Validate that the interval is positive.
4. Wait for the selected duration.
5. Display the reminder.

#### Q7. Continuous Water Reminder

**Concept:** `while` loop

**Requirements:**

- Create a reminder that repeats continuously.
- Wait for a fixed interval.
- Allow the user to stop the application.

**Steps to Solve:**

1. Create a `while` loop.
2. Wait for the selected interval.
3. Display the reminder.
4. Repeat the process.
5. Stop the program using an appropriate exit mechanism.

#### Q8. Reminder Counter

**Concept:** Variables and loops

**Requirements:**

- Count how many reminders have been displayed.
- Display the reminder number each time.
- Stop after five reminders.

**Steps to Solve:**

1. Create a counter variable.
2. Start the counter at zero.
3. Use a loop that runs five times.
4. Increase the counter after each reminder.
5. Display the counter with the reminder.

#### Q9. Display Elapsed Time

**Concept:** `time.time()`

**Requirements:**

- Record the starting time.
- Wait for a few seconds.
- Calculate elapsed time.
- Display the result.

**Steps to Solve:**

1. Record the starting timestamp.
2. Pause the program.
3. Record the ending timestamp.
4. Subtract the starting timestamp from the ending timestamp.
5. Display the elapsed time.

#### Q10. Handle Invalid Intervals

**Concept:** Exception handling and validation

**Requirements:**

- Ask the user for an interval.
- Reject non-numeric input.
- Reject zero and negative values.
- Display a helpful error message.

**Steps to Solve:**

1. Take interval input from the user.
2. Convert the input to an integer.
3. Handle invalid numeric conversion.
4. Check whether the value is greater than zero.
5. Display an  message.

### Level 3 — Practical Problems

#### Q11. Customizable Water Reminder

**Concept:** Functions, loops, and time

**Requirements:**

- Allow the user to select the reminder interval.
- Allow the user to select the number of reminders.
- Display reminders automatically.
- Display the reminder count.

**Steps to Solve:**

1. Create a function to accept reminder settings.
2. Validate the interval.
3. Validate the reminder count.
4. Create a loop for the selected number of reminders.
5. Wait for the selected interval.
6. Display each reminder with its number.
7. Display a completion message.

#### Q12. Water Reminder with Current Time

**Concept:** Time formatting and application logic

**Requirements:**

- Display the current time with each reminder.
- Repeat reminders at a fixed interval.
- Count the total reminders.
- Stop after the selected number of reminders.

**Steps to Solve:**

1. Create a function to get the current time.
2. Format the time using `time.strftime()`.
3. Create a reminder counter.
4. Wait for the selected interval.
5. Display the reminder and current time.
6. Repeat until the selected count is reached.
7. Display the total number of reminders.

---

## 8. Main Challenge — Drink Water Reminder Application

**Project Name:** Drink Water Reminder

Build a command-line application that reminds users to drink water at regular intervals.

### Required Features

1. Display an application welcome message.
2. Ask the user to set a reminder interval.
3. Allow the user to select the number of reminders.
4. Display reminders automatically.
5. Show the current time with every reminder.
6. Maintain a reminder counter.
7. Validate user input.
8. Handle invalid input.
9. Display a completion message.
10. Allow the user to stop the application safely.

### Suggested Menu

```text
=====================================
        DRINK WATER REMINDER
=====================================

1. Start Reminder
2. Set Reminder Interval
3. View Reminder Count
4. Exit

Enter your choice:
```

### Project Requirements

- Use the `time` module.
- Use `time.sleep()`.
- Use `time.strftime()`.
- Use loops.
- Use functions.
- Use conditional statements.
- Use exception handling.
- Validate user input.
- Keep the code organized.

### Suggested Project Structure

```text
Day35_Drink_Water_Reminder/
│
├── README.md
├── theory.py
├── practice/
│   ├── Q01.py
│   ├── Q02.py
│   ├── ...
│   └── Q12.py
│
└── project/
    └── drink_water_reminder.py
```

## 9. Optional Advanced Challenge — Desktop Notification

After completing the terminal version, improve the application using desktop notifications.

**Explore:** `plyer` library.

### Additional Requirements

- Display notifications outside the terminal.
- Set a notification title.
- Set a notification message.
- Set a notification timeout if supported.
- Handle library or notification errors.

**Note:** First complete the terminal-based application. Desktop notifications are an optional extension.

## 10. Debugging Practice

Find and fix the errors in these examples.

### Debugging Q1

```python
import time

print("Drink Water Reminder")

time.sleep()

print("Time to drink water!")
```

**Task:** Identify the missing argument in `time.sleep()`.

### Debugging Q2

```python
import time

for i in range(3):
    print("Drink Water")
    time.sleep("5")
```

**Task:** Identify the incorrect argument type passed to `time.sleep()`.

### Debugging Q3

```python
import time

count = 0

while count < 3:
    print("Drink Water")
    time.sleep(2)

print("Reminder completed")
```

**Task:** Identify why the loop does not stop and correct the counter logic.

### Debugging Q4

```python
import time

start = time.time()
time.sleep(3)

end = time.time()

elapsed = start - end

print("Elapsed time:", elapsed)
```

**Task:** Correct the subtraction order to calculate elapsed time properly.

### Debugging Q5

```python
import time

interval = input("Enter reminder interval: ")

time.sleep(interval)

print("Drink Water!")
```

**Task:** Identify why user input needs conversion before being passed to `time.sleep()`.

---

## 11. Interview Questions

1. What is the purpose of the `time` module in Python?
2. What does `time.sleep()` do?
3. What unit does `time.sleep()` use?
4. What is the difference between `time.time()` and `time.localtime()`?
5. What does `time.strftime()` do?
6. How can a `while` loop be used in a reminder application?
7. How can you stop an infinite loop?
8. How can you calculate elapsed time?
9. What is the purpose of exception handling?
10. What is the difference between terminal output and desktop notifications?
11. What is the `plyer` library used for?
12. Why should user input be validated before using it as a time interval?
13. How can you repeat reminders after a fixed duration?
14. Why is a counter useful in a reminder application?
15. How would you organize a reminder application using functions?

---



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

> **Quick memory trick:** `sleep` = wait, `loop` = repeat, `counter` = count, `strftime` = format time.

---

## 12. Day 35 Completion Checklist

- [ ] Understand the Drink Water Reminder application.
- [ ] Understand the `time` module.
- [ ] Practice `time.sleep()`.
- [ ] Practice `time.time()`.
- [ ] Practice `time.localtime()`.
- [ ] Practice `time.strftime()`.
- [ ] Understand loops and reminder intervals.
- [ ] Practice user input validation.
- [ ] Complete 12 practice questions.
- [ ] Solve 5 debugging questions.
- [ ] Build the Drink Water Reminder application.
- [ ] Try the optional desktop notification challenge.
- [ ] Answer interview questions.
- [ ] Push the work to GitHub.

---

## 13. GitHub Commit

```bash
git add .
git commit -m "Complete Day 35 Python Drink Water Reminder"
git push
```

---

## 🎯 Final Goal

After completing Day 35, I should be able to use Python's time-related functions, create repeated reminders, validate user input, and build a basic reminder application independently.

> First understand the time logic. Then build the reminder. Finally, improve it with desktop notifications.

**Day 35 Complete — Drink Water Reminder in Python.**
