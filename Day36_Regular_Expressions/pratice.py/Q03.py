# Q3. Check the Beginning of a String

# Concept: re.match()

# Requirements:

    # Create two different sentences.
    # Check whether each starts with a selected word.
    # Display the results.

# Steps to Solve:

    # Create two strings.
    # Select a pattern.
    # Apply re.match() to both strings.
    # Check the returned match objects.
    # Display whether the pattern occurs at the beginning.

#---------------------------------------------------------------------------------------------------------------------


import re

text = 'The sun dipped below the horizon, painting the sky in shades of orange and pink.'

text2 = 'A gentle breeze rustled the leaves, carrying the scent of blooming flowers through the garden.'

pattern = re.match(text,text2)

if pattern:
    print("Match found at the beginning")
else:
    print("No match at the beginning")