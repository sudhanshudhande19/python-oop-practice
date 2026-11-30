# Q1. Find a Word Using re.search()

# Concept: Pattern searching

# Requirements:

    # Create a sentence.
    # Search for a particular word.
    # Display whether the word exists.

# Steps to Solve:

    # Import the re module.
    # Create a string containing a sentence.
    # Select a word to search for.
    # Use re.search().
    # Check whether a match is returned.
    # Display an appropriate message.

#------------------------------------------------------------------------------------------------

import re

text = 'Here is a simple sentence: “Just give me a minute.”'

pattern = re.search('minute',text)

if pattern :
    print("Pattern found")
else:
    print("Pattern not found")