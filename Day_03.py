
# ============================================================
# DAY 3 - MATHEMATICS
# PROBLEM 3: DECIMAL TO BINARY CONVERSION
# ============================================================

# Definition:
# Decimal to binary converts a number from base 10
# into base 2.

# Example:
# Input: 24
# Output: 11000

def dec_to_bin(a):

    s = ""

    if a == 0:
        return "0"

    while a > 0:

        remainder = a % 2

        s = str(remainder) + s

        a = a // 2

    return s

# Main program
print("Binary:", dec_to_bin(24))

# Output:
# Binary: 11000

# Time Complexity: O(log a)
# Space Complexity: O(log a)
