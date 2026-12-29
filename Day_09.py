
# ============================================================
# DAY 9 - STACK AND QUEUE
# PROBLEM 1: STACK OPERATIONS
# ============================================================

# Definition:
# Stack follows LIFO (Last In, First Out).

def stack_operations():

    stack = []

    # Push elements
    stack.append(10)
    stack.append(20)
    stack.append(30)

    print("Stack:", stack)

    # Pop element
    removed = stack.pop()

    print("Popped Element:", removed)
    print("Stack After Pop:", stack)


stack_operations()


# Output:
# Stack: [10, 20, 30]
# Popped Element: 30
# Stack After Pop: [10, 20]


# Time Complexity: O(1) per append/pop
# Space Complexity: O(n)


# ============================================================
# PROBLEM 2: QUEUE OPERATIONS
# ============================================================

# Definition:
# Queue follows FIFO (First In, First Out).

from collections import deque

def queue_operations():

    queue = deque()

    # Enqueue elements
    queue.append(10)
    queue.append(20)
    queue.append(30)

    print("\nQueue:", list(queue))

    # Dequeue element
    removed = queue.popleft()

    print("Dequeued Element:", removed)
    print("Queue After Dequeue:", list(queue))


queue_operations()


# Output:
# Queue: [10, 20, 30]
# Dequeued Element: 10
# Queue After Dequeue: [20, 30]


# Time Complexity: O(1) per append/popleft
# Space Complexity: O(n)


# ============================================================
# PROBLEM 3: BALANCED PARENTHESES
# ============================================================

# Definition:
# Check whether brackets are correctly balanced
# using a stack.

# Example:
# Input: "{[()]}"
# Output: True

def is_balanced(expression):

    stack = []

    pairs = {
        ')': '(',
        ']': '[',
        '}': '{'
    }

    for char in expression:

        if char in "([{":
            stack.append(char)

        elif char in ")]}":

            if not stack or stack[-1] != pairs[char]:
                return False

            stack.pop()

    return len(stack) == 0


# Main Program
expression = "{[()]}"

print("\nBalanced Parentheses:", is_balanced(expression))


# Output:
# Balanced Parentheses: True

# Time Complexity: O(n)
# Space Complexity: O(n)
