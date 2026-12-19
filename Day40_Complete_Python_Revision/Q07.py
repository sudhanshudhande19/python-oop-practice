# Q07. Time Module

# Create a simple execution-time calculator.

# Steps:

    # Import the time module.
    # Record the start time using time.time().
    # Execute a small loop.
    # Record the ending time.
    # Calculate and display the execution time.

# ---------------------------------------------------------------------------\

import time

# Record start time
start_time = time.time()

# Execute a loop
for i in range(1000000):
    pass

# Record end time
end_time = time.time()

# Calculate execution time
execution_time = end_time - start_time

print(f"Execution Time: {execution_time:.6f} seconds")