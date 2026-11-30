# Q9. Extract Email Addresses

# Concept: Email pattern matching

# Requirements:

    # Create text containing multiple email-like addresses.
    # Extract all matching addresses.
    # Display them as a list.

# Steps to Solve:

    # Create a text string.
    # Write a basic email pattern.
    # Use re.findall().
    # Store the extracted addresses.
    # Display the result.
    # Test with different email formats.

#-------------------------------------------------------------------------------------------------------


import re


text = "Contact us at support123@gmail.com, info.office@yahoo.com, admin_01@company.org, and test.user99@outlook.com."

pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

pat =  r'\S+@\S+\.\S+'

emails = re.findall(pattern,text)
email = re.findall(pat,text)

print(emails)
print(email)