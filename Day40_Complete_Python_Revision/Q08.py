# Q08. Command-Line Calculator

# Create a calculator using command-line arguments.

# Steps:

    # Import argparse.
    # Accept two numbers from the command line.
    # Accept an operation such as add, subtract, multiply, or divide.
    # Perform the selected calculation.
    # Handle invalid operations and division by zero.

# -----------------------------------------------------------------------------------


import argparse


parser = argparse.ArgumentParser(description="Simple Calculator")


parser.add_argument("num1", type=float, help="First Number")
parser.add_argument("num2", type=float, help="Second Number")
parser.add_argument("operation", type=str,help="add, subtract, multiply, divide")


args = parser.parse_args()


if args.operation == "add":
    result = args.num1 + args.num2

elif args.operation == "subtract":
    result = args.num1 - args.num2

elif args.operation == "multiply":
    result = args.num1 * args.num2

elif args.operation == "divide":
    if args.num2 == 0:
        parser.error("Cannot divide by zero!")
    result = args.num1 / args.num2

else:
    parser.error("Invalid operation!")

print(f"Result: {result}")