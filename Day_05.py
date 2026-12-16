
# ============================================================
# DAY 5 - SEARCHING ALGORITHMS
# PROBLEM 1: LINEAR SEARCH
# ============================================================

# Definition:
# Linear Search checks each element one by one
# until the target element is found.

# Example:
# Array: [10, 20, 30, 40, 50]
# Target: 30
# Output: Element found at index 2

def linear_search(arr, target):

    i = 0

    while i < len(arr):

        if arr[i] == target:
            return i

        i += 1

    return -1


# Main program
arr = [10, 20, 30, 40, 50]

target = 30

result = linear_search(arr, target)

if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found")


# Output:
# Element found at index: 2

# Time Complexity: O(n)
# Space Complexity: O(1)



# ============================================================
# DAY 5 - SEARCHING ALGORITHMS
# PROBLEM 2: BINARY SEARCH
# ============================================================

# Definition:
# Binary Search repeatedly divides a sorted array
# into two halves to find the target element.

# Example:
# Array: [10, 20, 30, 40, 50, 60, 70]
# Target: 50
# Output: Element found at index 4

def binary_search(arr, target):

    low = 0

    high = len(arr) - 1

    while low <= high:

        mid = (low + high) // 2

        if arr[mid] == target:

            return mid

        elif arr[mid] < target:

            low = mid + 1

        else:

            high = mid - 1

    return -1


# Main program
arr = [10, 20, 30, 40, 50, 60, 70]

target = 50

result = binary_search(arr, target)

if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found")


# Output:
# Element found at index: 4

# Time Complexity: O(log n)
# Space Complexity: O(1)
