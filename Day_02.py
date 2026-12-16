
# ============================================================
# DAY 2 - MATHEMATICS
# PROBLEM 2: GCD (GREATEST COMMON DIVISOR)
# ============================================================

# Definition:
# GCD is the greatest number that divides two numbers
# without leaving a remainder.

# Example:
# Input: a = 6, b = 8
# Output: 2

def gcd(a, b):

    a = abs(a)
    b = abs(b)

    n = min(a, b)

    while n > 0:

        if a % n == 0 and b % n == 0:
            return n

        n -= 1

    return 0

# Main program
print("GCD:", gcd(6, 8))

# Output:
# GCD: 2

# Time Complexity: O(min(a, b))
# Space Complexity: O(1)
