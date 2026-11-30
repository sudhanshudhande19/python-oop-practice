# Q8. Validate a Basic 10-Digit Phone Pattern

# Concept: Quantifiers and anchors

# Requirements:

    # Ask the user to enter a phone number.
    # Check whether it contains exactly ten digits.
    # Display valid or invalid.

# Steps to Solve:

    # Take phone-number input.
    # Create a pattern using ^, $, and {10}.
    # Use re.match() or re.fullmatch().
    # Check whether the entire input matches.
    # Display the result.


#-------------------------------------------------------------------------------------------------------------------------

import re

text = input('enter The Phone Number = ')

pattern = r'^\d{10}$'

if re.fullmatch(pattern,text):
    print('valid phone no')
else:
    print('invalid phone no')