# Q5. Extract All Words

# Concept: \w+

# Requirements:

    # Create a sentence containing words and punctuation.
    # Extract word-like sequences.
    # Display the result.

# Steps to Solve:

    # Create a text variable.
    # Write a pattern using \w+.
    # Use re.findall().
    # Display the extracted sequences.
    # Observe how punctuation is handled.


#-------------------------------------------------------------------------------------------------------------
import re

text = "Python is easy to learn."

pattern = re.findall(r'\w+', text)

if pattern:
    print("Found words:", pattern)
else:
    print("Not found")