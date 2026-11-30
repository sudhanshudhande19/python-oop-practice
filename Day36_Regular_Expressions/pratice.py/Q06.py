# Q6. Extract Numbers from Mixed Text

# Concept: Character classes

# Requirements:

    # Create text containing letters, numbers, and symbols.
    # Extract only numbers.
    # Display all matches.

# Steps to Solve:

    # Create a mixed text string.
    # use a digit pattern.
    # Extract the numbers with re.findall().
    # Display the result.
    # Test with different input strings.

#---------------------------------------------------------------------------------------------------------------------

import re

import re

text = "Python123 is @awesome! Cost = $50, score: 95%."


pattern = re.findall(r'\d+',text)

print(pattern)