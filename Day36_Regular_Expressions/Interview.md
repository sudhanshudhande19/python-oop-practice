## 17. Interview Questions — Short & Easy Answers

### 1. What is a Regular Expression? 
**Answer:** RegEx is a way to search, extract, validate, or replace specific patterns in text.

### 2. What is the purpose of Python's re module?
Answer: Python's re module is used to work with regular expressions.

### 3. What is the difference between re.search() and re.match()?
**Answer:** search() looks throughout the string; match() checks only at the beginning.

### 4. What does re.findall() return?
**Answer:** findall() returns a list of all non-overlapping matches.

### 5. What is the purpose of re.sub()?
**Answer:** re.sub() replaces matching text with new text.

### 6. What is the use of re.split()?
**Answer:** re.split() divides a string into parts based on a pattern.

### 7. What does \d represent?
**Answer:** \d matches any digit from 0–9.

### 8. What does \w represent?
**Answer:** \w matches word characters: letters, digits, and underscores.

### 9. What does \s represent?
**Answer:** \s matches whitespace, such as spaces, tabs, and newlines.

### 10. What is the difference between * and +?
**Answer:** * means zero or more occurrences; + means one or more occurrences.

### 11. What does the ? quantifier mean?
**Answer:** ? means zero or one occurrence.

### 12. What is the purpose of {n}?
**Answer:** {n} matches a pattern exactly n times. For example, \d{4} matches four digits.

### 13. What do ^ and $ represent?
**Answer:** ^ represents the beginning of a string, and $ represents its end.

### 14. Why are raw strings commonly used in regex patterns?
**Answer:** Raw strings like r"..." preserve backslashes, making regex patterns easier to write.

### 15. How can you extract all numbers from a sentence?
**Answer:** Use re.findall(r"\d+", text) to extract all numbers from a sentence.

### 16. How can you find email-like patterns in text?
**Answer:** Create an email pattern and use re.findall(pattern, text).

### 17. What is the difference between re.search() and re.findall()?
**Answer:** search() returns the first match object; findall() returns a list of all matches.

### 18. How can you replace repeated spaces with a single space?
**Answer:** Use re.sub(r"\s+", " ", text) to replace repeated whitespace with a single space.

### 19. What is the difference between re.match() and re.fullmatch()?
**Answer:** match() checks from the beginning; fullmatch() requires the entire string to match the pattern.

### 20. Can a regex pattern guarantee that an email address is valid?
**Answer:** No. Regex can check the basic format, but it cannot guarantee that an email address is real or active.