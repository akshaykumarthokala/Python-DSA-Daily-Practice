
# ============================================================
# DAY 10 - LINKED LISTS
# ============================================================

# Node Class
# Each node contains data and a reference to the next node.

class Node:

    def __init__(self, data):
        self.data = data
        self.next = None


# ============================================================
# PROBLEM 1: CREATE AND TRAVERSE LINKED LIST
# ============================================================

def display(head):

    current = head

    while current:
        print(current.data, end=" -> ")
        current = current.next

    print("None")


# Create nodes
head = Node(10)
head.next = Node(20)
head.next.next = Node(30)

print("Linked List:")
display(head)

# Output:
# Linked List:
# 10 -> 20 -> 30 -> None

# Time Complexity: O(n)
# Space Complexity: O(1) auxiliary


# ============================================================
# PROBLEM 2: INSERT A NODE AT THE END
# ============================================================

def insert_at_end(head, data):

    new_node = Node(data)

    if head is None:
        return new_node

    current = head

    while current.next:
        current = current.next

    current.next = new_node

    return head


head = insert_at_end(head, 40)

print("\nAfter Insertion:")
display(head)

# Output:
# 10 -> 20 -> 30 -> 40 -> None

# Time Complexity: O(n)
# Space Complexity: O(1) auxiliary


# ============================================================
# PROBLEM 3: DELETE A NODE BY VALUE
# ============================================================

def delete_node(head, key):

    if head is None:
        return None

    if head.data == key:
        return head.next

    current = head

    while current.next:

        if current.next.data == key:
            current.next = current.next.next
            return head

        current = current.next

    return head


head = delete_node(head, 20)

print("\nAfter Deletion:")
display(head)

# Output:
# 10 -> 30 -> 40 -> None

# Time Complexity: O(n)
# Space Complexity: O(1)


# ============================================================
# PROBLEM 4: SEARCH AN ELEMENT
# ============================================================

def search_element(head, target):

    current = head
    index = 0

    while current:

        if current.data == target:
            return index

        current = current.next
        index += 1

    return -1


result = search_element(head, 30)

if result != -1:
    print("\nElement found at index:", result)
else:
    print("\nElement not found")

# Output:
# Element found at index: 1

# Time Complexity: O(n)
# Space Complexity: O(1)
