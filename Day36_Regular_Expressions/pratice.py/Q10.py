# Q10. Remove Extra Spaces

# Concept: re.sub() and whitespace

# Requirements:

    # Create a sentence containing extra spaces.
    # Replace repeated whitespace with a single space.
    # Display the cleaned sentence.

# Steps to Solve:

    # Create a string with multiple spaces or tabs.
    # Use a pattern that matches one or more whitespace characters.
    # Replace matching sequences with one space.
    # Display the cleaned text.

#---------------------------------------------------------------------------------------------------------------


import re

text = "Python    is\t\tan    easy\tlanguage   to learn."

pattern = re.sub(r'\s+',' ',text)

print(pattern)