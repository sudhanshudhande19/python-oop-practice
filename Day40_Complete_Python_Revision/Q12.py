# Q12. Generators

# Create a generator that produces even numbers.

# Steps:

    # Define a generator function.
    # Use yield to return even numbers.
    # Generate numbers from 1 to 50.
    # Use a loop to retrieve generated values.
    # Compare its behavior with a normal list.

# --------------------------------------------------------
# Generator function
def even_numbers():
    for num in range(1, 51):
        if num % 2 == 0:
            yield num

# Create generator object
gen = even_numbers()

# Retrieve values using loop
for number in gen:
    print(number, end=" ")