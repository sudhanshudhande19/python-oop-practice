# Q2. Extract All Numbers

# Concept: re.findall() and \d+

# Requirements:

    # Create a sentence containing multiple numbers.
    # Extract every number.
    # Display the numbers as a list.

# Steps to Solve:

    # Create a text variable.
    # Write a pattern that matches one or more digits.
    # Use re.findall().
    # Store the returned list.
    # Display the result.

#-------------------------------------------------------------------------------------------------------------

import re

text = "The project has a budget of ₹1,250,000, with 15 team members, each receiving a monthly allowance of ₹40,000, and a delivery deadline on 12 November 2026."

pattern = re.findall(r'\d+',text)

print(pattern)