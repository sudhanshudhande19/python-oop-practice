# Q7. Find Words Starting with a Capital Letter

# Concept: Character sets and boundaries

# Requirements:

    # Create a sentence with uppercase and lowercase words.
    # Extract words beginning with uppercase letters.

# Steps to Solve:

    # Create a sentence.
    # Use a character set for uppercase letters.
    # Use a pattern to match the remaining word characters.
    # Use re.findall().
    # Display the matching words.


#----------------------------------------------------------------------------------------------------------

import re

text = "Python JAVA Cpp are Programming Languages and AI ML DataScience are Popular Fields."

pattern = re.findall(r'\b[A-Z]\w*', text)

print(pattern)