# Q05. Magic Methods

# Create a Money class.

# Steps:

    # Store an amount in each object.
    # Implement __str__() to display the amount.
    # Implement __add__() to add two Money objects.
    # Implement __eq__() to compare two objects.
    # Test all implemented methods.

# -------------------------------------------------------------------------------------------------

class Money:
    def __init__(self, amount):
        self.amount = amount

    # Display amount
    def __str__(self):
        return f"₹{self.amount}"

    # Add two Money objects
    def __add__(self, other):
        return Money(self.amount + other.amount)

    # Compare two Money objects
    def __eq__(self, other):
        return self.amount == other.amount


# Creating objects
m1 = Money(500)
m2 = Money(300)
m3 = Money(500)

# Testing __str__()
print(m1)
print(m2)

# Testing __add__()
m4 = m1 + m2
print("Total Money:", m4)

# Testing __eq__()
print(m1 == m2)
print(m1 == m3)