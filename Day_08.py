
# ============================================================
# DAY 8 - HASHING AND PROBLEM SOLVING
# PROBLEM 1: FREQUENCY COUNT
# ============================================================

# Definition:
# Count the occurrences of each element using a dictionary.

def frequency_count(arr):

    frequency = {}

    for num in arr:

        if num in frequency:
            frequency[num] += 1
        else:
            frequency[num] = 1

    return frequency


# Main Program
numbers = [1, 2, 2, 3, 1, 4, 2]

print("Frequency Count:", frequency_count(numbers))


# Output:
# Frequency Count: {1: 2, 2: 3, 3: 1, 4: 1}

# Time Complexity: O(n) average
# Space Complexity: O(n)


# ============================================================
# PROBLEM 2: TWO SUM
# ============================================================

# Definition:
# Find two numbers whose sum equals the target.
# Return their indices.

# Example:
# Input: [2, 7, 11, 15], Target: 9
# Output: [0, 1]

def two_sum(arr, target):

    seen = {}

    for i, num in enumerate(arr):

        complement = target - num

        if complement in seen:
            return [seen[complement], i]

        seen[num] = i

    return []


# Main Program
numbers = [2, 7, 11, 15]
target = 9

print("Two Sum Indices:", two_sum(numbers, target))


# Output:
# Two Sum Indices: [0, 1]

# Time Complexity: O(n) average
# Space Complexity: O(n)


# ============================================================
# PROBLEM 3: CHECK DUPLICATE ELEMENTS
# ============================================================

# Definition:
# Check whether a list contains repeated elements.

# Example:
# Input: [1, 2, 3, 2, 4]
# Output: True

def contains_duplicate(arr):

    seen = set()

    for num in arr:

        if num in seen:
            return True

        seen.add(num)

    return False


# Main Program
numbers = [1, 2, 3, 2, 4]

print("Contains Duplicate:", contains_duplicate(numbers))


# Output:
# Contains Duplicate: True

# Time Complexity: O(n) average
# Space Complexity: O(n)
