
# ============================================================
# DAY 1 - MATHEMATICS
# PROBLEM 1: LCM (LEAST COMMON MULTIPLE)
# ============================================================

# Definition:
# LCM is the smallest positive number divisible by
# both given numbers.

# Example:
# Input: a = 8, b = 6
# Output: 24

# Approach:
# 1. Find the maximum of two numbers.
# 2. Check whether it is divisible by both numbers.
# 3. If not, increment the number.
# 4. Return the first common multiple.

def lcm(a, b):

    if a == 0 or b == 0:
        return 0

    a = abs(a)
    b = abs(b)

    n = max(a, b)

    while n <= a * b:

        if n % a == 0 and n % b == 0:
            return n

        n += 1

# Main program
print("LCM:", lcm(8, 6))

# Output:
# LCM: 24

# Time Complexity: O(a*b) upper bound
# Space Complexity: O(1)
