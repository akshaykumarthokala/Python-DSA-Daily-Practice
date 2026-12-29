
# ============================================================
# DAY 7 - RECURSION
# PROBLEM 1: FACTORIAL USING RECURSION
# ============================================================

# Definition:
# Factorial is the product of all positive integers
# from 1 to the given number.

# Example:
# Input: 5
# Output: 120

def factorial(n):

    # Base Case
    if n == 0 or n == 1:
        return 1

    # Recursive Case
    return n * factorial(n - 1)


# Main Program
number = 5

if number < 0:
    print("Factorial is not defined for negative numbers")
else:
    print("Factorial:", factorial(number))


# Output:
# Factorial: 120

# Time Complexity: O(n)
# Space Complexity: O(n)


# ============================================================
# PROBLEM 2: FIBONACCI SERIES USING RECURSION
# ============================================================

# Definition:
# Fibonacci series is a sequence where each number
# is the sum of the previous two numbers.

# Example:
# Input: 7
# Output: 0 1 1 2 3 5 8

def fibonacci(n):

    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


# Main Program
terms = 7

print("Fibonacci Series:")

for i in range(terms):
    print(fibonacci(i), end=" ")


# Output:
# Fibonacci Series:
# 0 1 1 2 3 5 8

# Time Complexity: O(2^n)
# Space Complexity: O(n)


# ============================================================
# PROBLEM 3: SUM OF DIGITS USING RECURSION
# ============================================================

# Definition:
# Calculate the sum of all digits of a number
# using recursive function calls.

# Example:
# Input: 1234
# Output: 10

def sum_of_digits(n):

    # Base Case
    if n == 0:
        return 0

    # Recursive Case
    return (n % 10) + sum_of_digits(n // 10)


# Main Program
number = 1234

print("\nSum of digits:", sum_of_digits(abs(number)))


# Output:
# Sum of digits: 10

# Time Complexity: O(log n)
# Space Complexity: O(log n)
