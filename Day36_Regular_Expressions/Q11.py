# Q11. Password Pattern Checker

# Concept: Character sets, quantifiers, and validation

# Requirements:

    # Ask the user to enter a password.
    # Check minimum length.
    # Check for uppercase letters.
    # Check for lowercase letters.
    # Check for digits.
    # Check for special characters.
    # Display which requirements are satisfied.

# Steps to Solve:

    # Take password input.
    # Check the minimum length.
    # Use re.search() to check for an uppercase letter.
    # Check for a lowercase letter.
    # Check for a digit.
    # Check for a special character.
    # Display the result of each condition.
    # Display whether the password meets all selected requirements.

#-------------------------------------------------------------------------------------------------------------
import re

# Take password input
password = input("Enter a password: ")

# Check requirements
length_check = len(password) >= 8
uppercase_check = bool(re.search(r"[A-Z]", password))
lowercase_check = bool(re.search(r"[a-z]", password))
digit_check = bool(re.search(r"\d", password))
special_check = bool(re.search(r"[@#$%^&*!?]", password))

# Display results
print("\nPassword Validation Results:")
print("Minimum Length (8 characters):", length_check)
print("Contains Uppercase Letter:", uppercase_check)
print("Contains Lowercase Letter:", lowercase_check)
print("Contains Digit:", digit_check)
print("Contains Special Character:", special_check)

# Final result
if (length_check and uppercase_check and lowercase_check
        and digit_check and special_check):
    print("\nPassword is Strong and Valid.")
else:
    print("\nPassword does not meet all requirements.")