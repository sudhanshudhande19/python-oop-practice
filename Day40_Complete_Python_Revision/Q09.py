# Q09. Walrus Operator

# Write a program using the walrus operator.

# Steps:

    # Ask the user to enter a number.
    # Use := inside a condition.
    # Continue accepting input while the number is not zero.
    # Count the entered numbers.
    # Display the total count.

# -------------------------------------------------------------------------------

count = 0

while (num := int(input("Enter a number (0 to stop): "))) != 0:
    count += 1

print("Total numbers entered:", count)