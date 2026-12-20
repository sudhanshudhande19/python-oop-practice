# Q14. Regular Expressions

# Create a text validation program.

# Steps:

    # Import the re module.
    # Create a sample text containing email addresses and phone numbers.
    # Use re.findall() to extract matching patterns.
    # Use re.search() to check a particular pattern.
    # Display all matching results.

# -------------------------------------------------------------------------------

import re

# Sample text
text = """
Contact us:
Email: rahul@gmail.com
Phone: 9876543210

Email: priya@yahoo.com
Phone: 8765432109

Email: admin@company.org
Phone: 7654321098
"""

# Email pattern
email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

# Phone pattern (Indian mobile numbers)
phone_pattern = r"\b[6-9]\d{9}\b"

# Extract email addresses
emails = re.findall(email_pattern, text)

# Extract phone numbers
phones = re.findall(phone_pattern, text)

# Display results
print("Email Addresses:")
for email in emails:
    print(email)

print("\nPhone Numbers:")
for phone in phones:
    print(phone)

# Search for a particular pattern
result = re.search(r"gmail\.com", text)

if result:
    print("\nGmail address found!")
else:
    print("\nGmail address not found!")