![Day 36 — Regular Expressions in Python](banner.svg)

# Day 36 — Regular Expressions (RegEx) in Python

## Before You Start — Day 36 in Simple Words

**Regular Expression (RegEx)** text ke andar kisi particular pattern ko dhoondhne ka tarika hai. Jaise kisi bade paragraph mein se mobile-number jaisi 10 digits, email address, numbers ya capital letter se shuru hone wale words nikalna.

### Easy example

Text: `My contact is 9876543210 and email is hello@gmail.com`

- `\d+` numbers ko find karta hai.
- `\w+` word characters ko find karta hai.
- `re.findall()` saare matching results list mein deta hai.
- `re.search()` pehla match dhoondhta hai.

### Day 36 mein kya seekhenge?

1. `re` module se text patterns search karna.
2. `search()`, `match()`, `findall()` aur `sub()` ka use.
3. Special symbols, character sets aur quantifiers samajhna.
4. Email-like text, phone-number-like text aur numbers extract karna.
5. Text Pattern Analyzer project banana.

### Quick memory trick

| Function / Symbol | Yaad rakhne ka simple meaning |
|---|---|
| `re.search()` | Kahin bhi pehla match |
| `re.match()` | Sirf beginning par match |
| `re.findall()` | Saare matches ki list |
| `re.sub()` | Match ko replace karo |
| `\d` | Digit |
| `\w` | Word character |
| `\s` | Space / whitespace |
| `+` | One or more |
| `*` | Zero or more |
| `?` | Zero or one |

**Important:** Regex pattern match milne ka matlab hamesha real-world data valid hona nahi hota. Jaise basic email regex email jaisa text pakad sakta hai, lekin email account ke active hone ki guarantee nahi deta.

---

# 🐍 Day 36 — Regular Expressions (RegEx) in Python

## 🎯 Learning Objectives

By completing Day 36, I will be able to:

- Understand Regular Expressions.
- Work with Python's `re` module.
- Understand regex patterns and special characters.
- Use `re.search()`.
- Use `re.findall()`.
- Use `re.match()`.
- Use `re.sub()`.
- Understand character classes and quantifiers.
- Extract emails, phone numbers, and other patterns.
- Build a Text Pattern Analyzer.

---

## 1. Introduction to Regular Expressions

**Regular Expression (RegEx)** is a sequence of characters used to define a search pattern in text.

It helps us find, extract, validate, or replace specific text patterns.

### Real-World Examples

- Find email addresses in a document.
- Extract phone numbers from text.
- Check whether a password follows certain rules.
- Find all numbers in a sentence.
- Replace unwanted words.
- Validate basic input formats.

### Example

Suppose we have this text:

```text
My name is Rahul. My phone number is 9876543210.
My email is rahul@gmail.com.
```

We can use Regular Expressions to extract:

- Phone number: `9876543210`
- Email: `rahul@gmail.com`

---

## 2. Understanding the `re` Module

Python provides a built-in module called `re` for working with regular expressions.

### Importing the Module

```python
import re
```

The `re` module provides functions for searching, matching, extracting, and replacing text patterns.

---

## 3. Important Regex Functions

| Function        | Purpose                                                |
| --------------- | ------------------------------------------------------ |
| `re.search()`   | Finds the first match anywhere in the string           |
| `re.findall()`  | Returns all non-overlapping matches                    |
| `re.match()`    | Checks for a match only at the beginning of the string |
| `re.sub()`      | Replaces matched patterns with new text                |
| `re.split()`    | Splits a string using a pattern                        |
| `re.finditer()` | Returns an iterator of match objects                   |

---

## 4. Understanding `re.search()`

`re.search()` searches for the first occurrence of a pattern anywhere in a string.

### Example

```python
import re

text = "Python is a powerful programming language."

result = re.search("Python", text)

if result:
    print("Pattern found")
else:
    print("Pattern not found")
```

### Explanation

1. Import the `re` module.
2. Create a text variable.
3. Use `re.search()` to search for the word.
4. Check whether a match was found.
5. Display the result.

**Remember:** `re.search()` searches throughout the string, not only at the beginning.

---

## 5. Understanding `re.findall()`

`re.findall()` returns all non-overlapping matches of a pattern as a list.

### Example

```python
import re

text = "I have 10 books, 20 pens and 30 pencils."

numbers = re.findall(r"\d+", text)

print(numbers)
```

### Output

```text
['10', '20', '30']
```

### Explanation

- `\d` matches a digit from 0 to 9.
- `+` means one or more repetitions.
- `\d+` matches one or more consecutive digits.
- `findall()` returns every matching number.

---

## 6. Understanding `re.match()`

`re.match()` checks whether a pattern matches at the beginning of a string.

### Example

```python
import re

text = "Python is easy to learn."

result = re.match("Python", text)

if result:
    print("Match found at the beginning")
else:
    print("No match at the beginning")
```

**Important Difference:**

- `re.match()` checks from the beginning.
- `re.search()` searches anywhere in the string.

---

## 7. Understanding `re.sub()`

`re.sub()` replaces matched patterns with another string.

### Example

```python
import re

text = "I love Java. Java is powerful."

new_text = re.sub("Java", "Python", text)

print(new_text)
```

### Output

```text
I love Python. Python is powerful.
```

**Remember:** `re.sub()` is useful for replacing text based on patterns.

---

## 8. Understanding Special Regex Characters

Regex uses special characters to define patterns.

| Character | Meaning                      | Example   |
| --------- | ---------------------------- | --------- |
| `.`       | Any character except newline | `a.c`     |
| `^`       | Beginning of string          | `^Hello`  |
| `$`       | End of string                | `end$`    |
| `*`       | Zero or more repetitions     | `ab*`     |
| `+`       | One or more repetitions      | `ab+`     |
| `?`       | Zero or one repetition       | `colou?r` |
| `{n}`     | Exactly n repetitions        | `\d{4}`   |
| `{n,m}`   | Between n and m repetitions  | `\d{2,4}` |
| `[]`      | Character set                | `[abc]`   |
| `[^]`     | Negated character set        | `[^0-9]`  |
| `\d`      | Any digit                    | `\d+`     |
| `\D`      | Any non-digit                | `\D+`     |
| `\w`      | Word character               | `\w+`     |
| `\W`      | Non-word character           | `\W+`     |
| `\s`      | Whitespace                   | `\s+`     |
| `\S`      | Non-whitespace               | `\S+`     |

---

## 9. Understanding Character Sets

Square brackets `[]` allow us to match characters from a specified set.

### Examples

| Pattern     | Meaning                   |
| ----------- | ------------------------- |
| `[abc]`     | Matches a, b, or c        |
| `[a-z]`     | Matches lowercase letters |
| `[A-Z]`     | Matches uppercase letters |
| `[0-9]`     | Matches digits            |
| `[a-zA-Z]`  | Matches English letters   |
| `[0-9]{10}` | Matches exactly 10 digits |

### Example

```python
import re

text = "My marks are 85 and 90."

result = re.findall(r"[0-9]+", text)

print(result)
```

---

## 10. Understanding Quantifiers

Quantifiers specify how many times a character or pattern can repeat.

| Quantifier | Meaning              |
| ---------- | -------------------- |
| `*`        | Zero or more         |
| `+`        | One or more          |
| `?`        | Zero or one          |
| `{3}`      | Exactly three        |
| `{2,5}`    | Between two and five |

### Example

```python
import re

text = "a aa aaa aaaa"

result = re.findall(r"a{2,3}", text)

print(result)
```

This pattern matches groups containing two or three consecutive `a` characters.

---

## 11. Why Use Raw Strings?

In Python, regex patterns are commonly written using raw strings with the `r` prefix.

Example:

```python
pattern = r"\d+"
```

Raw strings make it easier to write backslashes in regular expressions without Python interpreting them as ordinary string escape sequences.

**Remember:** Prefer raw strings when writing regex patterns.

---

## 12. Email Pattern Extraction

A simple pattern can extract email-like text from a sentence.

### Example

```python
import re

text = "Contact us at support@gmail.com"

pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

emails = re.findall(pattern, text)

print(emails)
```

**Note:** This is a basic email pattern for practice. Real email validation is more complicated.

---

## 13. Phone Number Pattern Extraction

We can use regular expressions to find phone-number-like patterns.

### Example

```python
import re

text = "Call me at 9876543210"

pattern = r"\b[0-9]{10}\b"

numbers = re.findall(pattern, text)

print(numbers)
```

This example finds exactly ten consecutive digits bounded by word boundaries.

**Note:** Finding a ten-digit pattern does not prove that the number is active or belongs to a valid person.

---

# 14. Practice Questions

Solve each question independently. Follow the requirements and steps.

## Level 1 — Basic Practice

### Q1. Find a Word Using `re.search()`

**Concept:** Pattern searching

**Requirements:**

- Create a sentence.
- Search for a particular word.
- Display whether the word exists.

**Steps to Solve:**

1. Import the `re` module.
2. Create a string containing a sentence.
3. Select a word to search for.
4. Use `re.search()`.
5. Check whether a match is returned.
6. Display an appropriate message.

### Q2. Extract All Numbers

**Concept:** `re.findall()` and `\d+`

**Requirements:**

- Create a sentence containing multiple numbers.
- Extract every number.
- Display the numbers as a list.

**Steps to Solve:**

1. Create a text variable.
2. Write a pattern that matches one or more digits.
3. Use `re.findall()`.
4. Store the returned list.
5. Display the result.

### Q3. Check the Beginning of a String

**Concept:** `re.match()`

**Requirements:**

- Create two different sentences.
- Check whether each starts with a selected word.
- Display the results.

**Steps to Solve:**

1. Create two strings.
2. Select a pattern.
3. Apply `re.match()` to both strings.
4. Check the returned match objects.
5. Display whether the pattern occurs at the beginning.

### Q4. Replace a Word

**Concept:** `re.sub()`

**Requirements:**

- Create a sentence containing a repeated word.
- Replace that word with another word.
- Display the updated sentence.

**Steps to Solve:**

1. Create a text variable.
2. Select the word to replace.
3. Select its replacement.
4. Use `re.sub()`.
5. Display the modified text.

### Q5. Extract All Words

**Concept:** `\w+`

**Requirements:**

- Create a sentence containing words and punctuation.
- Extract word-like sequences.
- Display the result.

**Steps to Solve:**

1. Create a text variable.
2. Write a pattern using `\w+`.
3. Use `re.findall()`.
4. Display the extracted sequences.
5. Observe how punctuation is handled.

---

## Level 2 — Logic Building

### Q6. Extract Numbers from Mixed Text

**Concept:** Character classes

**Requirements:**

- Create text containing letters, numbers, and symbols.
- Extract only numbers.
- Display all matches.

**Steps to Solve:**

1. Create a mixed text string.
2. Use a digit pattern.
3. Extract the numbers with `re.findall()`.
4. Display the result.
5. Test with different input strings.

### Q7. Find Words Starting with a Capital Letter

**Concept:** Character sets and boundaries

**Requirements:**

- Create a sentence with uppercase and lowercase words.
- Extract words beginning with uppercase letters.

**Steps to Solve:**

1. Create a sentence.
2. Use a character set for uppercase letters.
3. Use a pattern to match the remaining word characters.
4. Use `re.findall()`.
5. Display the matching words.

### Q8. Validate a Basic 10-Digit Phone Pattern

**Concept:** Quantifiers and anchors

**Requirements:**

- Ask the user to enter a phone number.
- Check whether it contains exactly ten digits.
- Display valid or invalid.

**Steps to Solve:**

1. Take phone-number input.
2. Create a pattern using `^`, `$`, and `{10}`.
3. Use `re.match()` or `re.fullmatch()`.
4. Check whether the entire input matches.
5. Display the result.

### Q9. Extract Email Addresses

**Concept:** Email pattern matching

**Requirements:**

- Create text containing multiple email-like addresses.
- Extract all matching addresses.
- Display them as a list.

**Steps to Solve:**

1. Create a text string.
2. Write a basic email pattern.
3. Use `re.findall()`.
4. Store the extracted addresses.
5. Display the result.
6. Test with different email formats.

### Q10. Remove Extra Spaces

**Concept:** `re.sub()` and whitespace

**Requirements:**

- Create a sentence containing extra spaces.
- Replace repeated whitespace with a single space.
- Display the cleaned sentence.

**Steps to Solve:**

1. Create a string with multiple spaces or tabs.
2. Use a pattern that matches one or more whitespace characters.
3. Replace matching sequences with one space.
4. Display the cleaned text.

---

## Level 3 — Practical Problems

### Q11. Password Pattern Checker

**Concept:** Character sets, quantifiers, and validation

**Requirements:**

- Ask the user to enter a password.
- Check minimum length.
- Check for uppercase letters.
- Check for lowercase letters.
- Check for digits.
- Check for special characters.
- Display which requirements are satisfied.

**Steps to Solve:**

1. Take password input.
2. Check the minimum length.
3. Use `re.search()` to check for an uppercase letter.
4. Check for a lowercase letter.
5. Check for a digit.
6. Check for a special character.
7. Display the result of each condition.
8. Display whether the password meets all selected requirements.

### Q12. Text Pattern Extractor

**Concept:** Combining regex functions

**Requirements:**

- Accept a paragraph from the user.
- Extract email addresses.
- Extract phone-number-like patterns.
- Extract numbers.
- Count word-like sequences.
- Display all extracted information.

**Steps to Solve:**

1. Accept paragraph input.
2. Create a basic email pattern.
3. Create a ten-digit phone pattern.
4. Create a number pattern.
5. Use `re.findall()` for extraction.
6. Count the extracted words.
7. Display each result separately.
8. Test with different paragraphs.

---

# 15. Main Challenge — Text Pattern Analyzer

**Project Name:** Text Pattern Analyzer

Build a command-line application that searches, extracts, validates, and replaces text patterns.

## Required Features

1. Accept text from the user.
2. Search for a specific word.
3. Extract all numbers.
4. Extract all email-like addresses.
5. Extract ten-digit phone-number-like patterns.
6. Extract words beginning with uppercase letters.
7. Replace a selected word.
8. Remove extra whitespace.
9. Count the total word-like sequences.
10. Display a summary of extracted information.
11. Handle empty input.
12. Allow the user to repeat operations.

## Suggested Menu

```text
=====================================
         TEXT PATTERN ANALYZER
=====================================

1. Search for a Word
2. Extract Numbers
3. Extract Email Addresses
4. Extract Phone Numbers
5. Find Capitalized Words
6. Replace a Word
7. Remove Extra Spaces
8. Count Words
9. Exit

Enter your choice:
```

## Project Requirements

- Use the `re` module.
- Use `re.search()`.
- Use `re.findall()`.
- Use `re.match()` or `re.fullmatch()` where appropriate.
- Use `re.sub()`.
- Use functions.
- Use loops and conditional statements.
- Validate user input.
- Handle invalid menu choices.
- Keep the program organized.

## Suggested Project Structure

```text
Day36_Regular_Expressions/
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
    └── text_pattern_analyzer.py
```

---

# 16. Debugging Practice

Find and fix the errors in these examples.

### Debugging Q1

```python
import re

text = "Python is easy"

result = re.search("Java", text)

print(result.group())
```

**Task:** Identify why calling `group()` fails when no match is found. Add a suitable check.

### Debugging Q2

```python
import re

text = "My age is 21"

numbers = re.findall("\d+", text)

print(numbers)
```

**Task:** Rewrite the regex pattern using a raw string.

### Debugging Q3

```python
import re

text = "Python is powerful"

result = re.match("powerful", text)

print(result)
```

**Task:** Explain why `re.match()` does not find the word and choose an appropriate function.

### Debugging Q4

```python
import re

text = "I like Java"

new_text = re.sub("Java", text)

print(new_text)
```

**Task:** Identify the missing replacement argument in `re.sub()`.

### Debugging Q5

```python
import re

phone = "9876543210"

pattern = r"\d{10}"

if re.search(pattern, phone):
    print("Valid phone number")
else:
    print("Invalid phone number")
```

**Task:** Improve the validation so that the entire input must contain exactly ten digits, not just a ten-digit substring.

---

# 17. Interview Questions — Short & Easy Answers

1. What is a Regular Expression?
   **Answer:** RegEx text mein kisi pattern ko search, extract, validate ya replace karne ka tarika hai.

2. What is the purpose of Python's `re` module?
   **Answer:** Python ka `re` module regular expressions par kaam karne ke liye hota hai.

3. What is the difference between `re.search()` and `re.match()`?
   **Answer:** `search()` poore text mein dhoondhta hai; `match()` sirf beginning par check karta hai.

4. What does `re.findall()` return?
   **Answer:** `findall()` pattern ke saare non-overlapping matches ki list return karta hai.

5. What is the purpose of `re.sub()`?
   **Answer:** `re.sub()` matching text ko naye text se replace karta hai.

6. What is the use of `re.split()`?
   **Answer:** `re.split()` pattern ke basis par string ko parts mein todta hai.

7. What does `\d` represent?
   **Answer:** `\d` kisi bhi digit `0–9` ko represent karta hai.

8. What does `\w` represent?
   **Answer:** `\w` word character ko match karta hai: letters, digits aur underscore.

9. What does `\s` represent?
   **Answer:** `\s` whitespace ko match karta hai, jaise space, tab aur newline.

10. What is the difference between `*` and `+`?
   **Answer:** `*` zero ya zyada baar; `+` one ya zyada baar match karta hai.

11. What does the `?` quantifier mean?
   **Answer:** `?` ka matlab zero ya one occurrence hota hai.

12. What is the purpose of `{n}`?
   **Answer:** `{n}` pattern ko exactly `n` times match karta hai; jaise `\d{4}` four digits.

13. What do `^` and `$` represent?
   **Answer:** `^` string ki beginning aur `$` string ke end ko show karta hai.

14. Why are raw strings commonly used in regex patterns?
   **Answer:** Raw string `r"..."` backslash ko as-it-is rakhti hai, isliye regex likhna easy hota hai.

15. How can you extract all numbers from a sentence?
   **Answer:** `re.findall(r"\d+", text)` se sentence ke saare numbers mil sakte hain.

16. How can you find email-like patterns in text?
   **Answer:** Email-like pattern banakar `re.findall(pattern, text)` use karte hain.

17. What is the difference between `re.search()` and `re.findall()`?
   **Answer:** `search()` first match object deta hai; `findall()` saare matches ki list deta hai.

18. How can you replace repeated spaces with a single space?
   **Answer:** `re.sub(r"\s+", " ", text)` repeated whitespace ko single space bana deta hai.

19. What is the difference between `re.match()` and `re.fullmatch()`?
   **Answer:** `match()` beginning se match karta hai; `fullmatch()` poori string ko pattern se match karna zaroori banata hai.

20. Can a regex pattern guarantee that an email address is valid?
   **Answer:** Nahi. Regex basic format check kar sakta hai, lekin email ke actual/active hone ki guarantee nahi deta.


---

---

# 18. Day 36 Completion Checklist

- [ ] Understand Regular Expressions.
- [ ] Import and use the `re` module.
- [ ] Practice `re.search()`.
- [ ] Practice `re.findall()`.
- [ ] Practice `re.match()`.
- [ ] Practice `re.sub()`.
- [ ] Understand special regex characters.
- [ ] Understand character sets.
- [ ] Understand quantifiers.
- [ ] Practice extracting numbers.
- [ ] Practice extracting email-like patterns.
- [ ] Practice phone-number pattern matching.
- [ ] Complete 12 practice questions.
- [ ] Solve 5 debugging questions.
- [ ] Build Text Pattern Analyzer.
- [ ] Answer interview questions.
- [ ] Push the work to GitHub.

---

# 19. GitHub Commit

```bash
git add .
git commit -m "Complete Day 36 Python Regular Expressions Practice"
git push
```

---

# 🎯 Final Goal

After completing Day 36, I should be able to write basic regular expression patterns, search and extract information from text, replace matching patterns, and build a practical text analyzer independently.

> Understand the pattern first. Then learn how to search, extract, validate, and replace text.

**Day 36 Complete — Regular Expressions in Python.**
