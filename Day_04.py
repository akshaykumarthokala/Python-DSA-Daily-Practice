
# ============================================================
# DAY 4 - MATHEMATICS
# PROBLEM 4: BINARY TO DECIMAL CONVERSION
# ============================================================

# Definition:
# Converts a binary number into its decimal equivalent.

# Example:
# Input: "0101"
# Output: 5

def bin_to_dec(a):

    n = len(a)
    i = 0
    dec = 0

    while i < n:

        digit = int(a[i])

        if digit not in (0, 1):
            raise ValueError("Invalid binary number")

        dec = dec + digit * 2 ** (n - i - 1)

        i += 1

    return dec

# Main program
print("Decimal:", bin_to_dec("0101"))

# Output:
# Decimal: 5

# Time Complexity: O(n)
# Space Complexity: O(1)
