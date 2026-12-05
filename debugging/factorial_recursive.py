#!/usr/bin/python3
import sys


def factorial(n):
    """
    Calculate the factorial of a non-negative integer recursively.

    Parameters:
        n (int): The non-negative integer whose factorial is computed.

    Returns:
        int: The factorial of n (n!). Returns 1 when n is 0.
    """
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)


# Read the number from the first command line argument,
# compute its factorial and print the result.
f = factorial(int(sys.argv[1]))
print(f)
