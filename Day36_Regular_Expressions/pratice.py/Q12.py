# Q12. Text Pattern Extractor

# Concept: Combining regex functions

# Requirements:

    # Accept a paragraph from the user.
    # Extract email addresses.
    # Extract phone-number-like patterns.
    # Extract numbers.
    # Count word-like sequences.
    # Display all extracted information.

# Steps to Solve:

    # Accept paragraph input.
    # Create a basic email pattern.
    # Create a ten-digit phone pattern.
    # Create a number pattern.
    # Use re.findall() for extraction.
    # Count the extracted words.
    # Display each result separately.
    # Test with different paragraphs.

#------------------------------------------------------------------------------


import re

# Accept paragraph input
text = input("Enter a paragraph:\n")

# Regex patterns
email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
phone_pattern = r'\b\d{10}\b'
number_pattern = r'\b\d+\b'
word_pattern = r'\b\w+\b'

# Extract data
emails = re.findall(email_pattern, text)
phones = re.findall(phone_pattern, text)
numbers = re.findall(number_pattern, text)
words = re.findall(word_pattern, text)

# Display results
print("\n----- Extracted Information -----")

print("Email Addresses:")
print(emails)

print("\nPhone Numbers:")
print(phones)

print("\nNumbers:")
print(numbers)

print("\nWord Count:")
print(len(words))

print("\nWords:")
print(words)