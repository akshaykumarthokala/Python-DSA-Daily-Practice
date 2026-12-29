
# ============================================================
# DAY 6 - SORTING ALGORITHMS
# ============================================================

# 1. BUBBLE SORT

# Definition:
# Bubble Sort compares adjacent elements and swaps
# them if they are in the wrong order.

def bubble_sort(arr):

    n = len(arr)

    for i in range(n):

        for j in range(0, n - i - 1):

            if arr[j] > arr[j + 1]:

                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr


# 2. SELECTION SORT

# Definition:
# Selection Sort repeatedly selects the smallest
# element and places it in the correct position.

def selection_sort(arr):

    n = len(arr)

    for i in range(n):

        min_index = i

        for j in range(i + 1, n):

            if arr[j] < arr[min_index]:
                min_index = j

        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


# 3. INSERTION SORT

# Definition:
# Insertion Sort builds a sorted array one element
# at a time by inserting elements into the correct position.

def insertion_sort(arr):

    for i in range(1, len(arr)):

        key = arr[i]

        j = i - 1

        while j >= 0 and arr[j] > key:

            arr[j + 1] = arr[j]

            j -= 1

        arr[j + 1] = key

    return arr


# MAIN PROGRAM

numbers = [64, 25, 12, 22, 11]

print("Original Array:", numbers)

print("Bubble Sort:", bubble_sort(numbers.copy()))

print("Selection Sort:", selection_sort(numbers.copy()))

print("Insertion Sort:", insertion_sort(numbers.copy()))


# OUTPUT:
# Original Array: [64, 25, 12, 22, 11]
# Bubble Sort: [11, 12, 22, 25, 64]
# Selection Sort: [11, 12, 22, 25, 64]
# Insertion Sort: [11, 12, 22, 25, 64]


# TIME COMPLEXITY:
# Bubble Sort: O(n²) worst case
# Selection Sort: O(n²)
# Insertion Sort: O(n²) worst case

# SPACE COMPLEXITY:
# All three: O(1) auxiliary space
