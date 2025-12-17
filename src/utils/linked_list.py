"""
Linked List implementation with reverse, sort, and merge operations.
"""


class Node:
    """Node class for singly linked list."""

    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    """Singly linked list implementation."""

    def __init__(self):
        self.head = None

    def append(self, data):
        """Add a node to the end of the list."""
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def to_list(self):
        """Convert linked list to Python list."""
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result

    def __str__(self):
        """String representation of the linked list."""
        return " -> ".join(map(str, self.to_list()))


def reverse_linked_list(linked_list):
    """
    Reverse a singly linked list by changing references between nodes.

    Args:
        linked_list: LinkedList object to reverse

    Returns:
        LinkedList: Reversed linked list
    """
    prev = None
    current = linked_list.head

    while current:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node

    linked_list.head = prev
    return linked_list


def merge_sort_linked_list(linked_list):
    """
    Sort a singly linked list using merge sort algorithm.

    Args:
        linked_list: LinkedList object to sort

    Returns:
        LinkedList: Sorted linked list
    """
    if not linked_list.head:
        return linked_list

    linked_list.head = _merge_sort_helper(linked_list.head)
    return linked_list


def _merge_sort_helper(head):
    """Helper function for merge sort."""
    if not head or not head.next:
        return head

    middle = _get_middle(head)
    next_to_middle = middle.next
    middle.next = None

    left = _merge_sort_helper(head)
    right = _merge_sort_helper(next_to_middle)

    return _merge_sorted_nodes(left, right)


def _get_middle(head):
    """Find the middle node of a linked list using slow/fast pointers."""
    if not head:
        return head

    slow = head
    fast = head

    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next

    return slow


def _merge_sorted_nodes(left, right):
    """Merge two sorted linked lists at the node level."""
    if not left:
        return right
    if not right:
        return left

    if left.data <= right.data:
        result = left
        result.next = _merge_sorted_nodes(left.next, right)
    else:
        result = right
        result.next = _merge_sorted_nodes(left, right.next)

    return result


def merge_sorted_lists(list1, list2):
    """
    Merge two sorted linked lists into one sorted linked list.

    Args:
        list1: First sorted LinkedList
        list2: Second sorted LinkedList

    Returns:
        LinkedList: Merged sorted linked list
    """
    merged = LinkedList()
    merged.head = _merge_sorted_nodes(list1.head, list2.head)
    return merged
