# Q13. Function Caching

# Create a Fibonacci function using caching.

# Steps:

    # Import lru_cache from functools.
    # Define a recursive Fibonacci function.
    # Apply @lru_cache.
    # Calculate several Fibonacci values.
    # Display cache information using cache_info().

# ----------------------------------------------------------------

from functools import lru_cache

# Apply caching decorator
@lru_cache(maxsize=None)
def fibonacci(n):

    if n <= 1:
        return n

    return fibonacci(n-1) + fibonacci(n-2)


# Calculate Fibonacci values
for i in range(10):
    print(f"Fibonacci({i}) = {fibonacci(i)}")

# Display cache information
print("\nCache Information:")
print(fibonacci.cache_info())