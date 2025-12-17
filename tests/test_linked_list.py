"""Tests for linked list operations."""

import pytest
from src.utils.linked_list import (
    LinkedList,
    Node,
    reverse_linked_list,
    merge_sort_linked_list,
    merge_sorted_lists
)


class TestLinkedList:
    """Test LinkedList class."""

    def test_create_empty_list(self):
        """Test creating an empty linked list."""
        ll = LinkedList()
        assert ll.head is None
        assert ll.to_list() == []

    def test_append_single_element(self):
        """Test appending a single element."""
        ll = LinkedList()
        ll.append(5)
        assert ll.head.data == 5
        assert ll.to_list() == [5]

    def test_append_multiple_elements(self):
        """Test appending multiple elements."""
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.to_list() == [1, 2, 3]

    def test_string_representation(self):
        """Test string representation of linked list."""
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert str(ll) == "1 -> 2 -> 3"


class TestReverseLinkedList:
    """Test reverse_linked_list function."""

    def test_reverse_empty_list(self):
        """Test reversing an empty list."""
        ll = LinkedList()
        reverse_linked_list(ll)
        assert ll.to_list() == []

    def test_reverse_single_element(self):
        """Test reversing a list with one element."""
        ll = LinkedList()
        ll.append(5)
        reverse_linked_list(ll)
        assert ll.to_list() == [5]

    def test_reverse_multiple_elements(self):
        """Test reversing a list with multiple elements."""
        ll = LinkedList()
        for i in [1, 2, 3, 4, 5]:
            ll.append(i)
        reverse_linked_list(ll)
        assert ll.to_list() == [5, 4, 3, 2, 1]

    def test_reverse_twice(self):
        """Test reversing a list twice returns to original."""
        ll = LinkedList()
        for i in [1, 2, 3]:
            ll.append(i)
        original = ll.to_list()
        reverse_linked_list(ll)
        reverse_linked_list(ll)
        assert ll.to_list() == original


class TestMergeSortLinkedList:
    """Test merge_sort_linked_list function."""

    def test_sort_empty_list(self):
        """Test sorting an empty list."""
        ll = LinkedList()
        merge_sort_linked_list(ll)
        assert ll.to_list() == []

    def test_sort_single_element(self):
        """Test sorting a list with one element."""
        ll = LinkedList()
        ll.append(5)
        merge_sort_linked_list(ll)
        assert ll.to_list() == [5]

    def test_sort_already_sorted(self):
        """Test sorting an already sorted list."""
        ll = LinkedList()
        for i in [1, 2, 3, 4, 5]:
            ll.append(i)
        merge_sort_linked_list(ll)
        assert ll.to_list() == [1, 2, 3, 4, 5]

    def test_sort_reverse_sorted(self):
        """Test sorting a reverse sorted list."""
        ll = LinkedList()
        for i in [5, 4, 3, 2, 1]:
            ll.append(i)
        merge_sort_linked_list(ll)
        assert ll.to_list() == [1, 2, 3, 4, 5]

    def test_sort_random_order(self):
        """Test sorting a randomly ordered list."""
        ll = LinkedList()
        for i in [3, 1, 4, 1, 5, 9, 2, 6]:
            ll.append(i)
        merge_sort_linked_list(ll)
        assert ll.to_list() == [1, 1, 2, 3, 4, 5, 6, 9]

    def test_sort_with_duplicates(self):
        """Test sorting a list with duplicate values."""
        ll = LinkedList()
        for i in [3, 1, 2, 1, 3, 2]:
            ll.append(i)
        merge_sort_linked_list(ll)
        assert ll.to_list() == [1, 1, 2, 2, 3, 3]


class TestMergeSortedLists:
    """Test merge_sorted_lists function."""

    def test_merge_two_empty_lists(self):
        """Test merging two empty lists."""
        ll1 = LinkedList()
        ll2 = LinkedList()
        result = merge_sorted_lists(ll1, ll2)
        assert result.to_list() == []

    def test_merge_empty_with_nonempty(self):
        """Test merging an empty list with a non-empty list."""
        ll1 = LinkedList()
        ll2 = LinkedList()
        for i in [1, 3, 5]:
            ll2.append(i)
        result = merge_sorted_lists(ll1, ll2)
        assert result.to_list() == [1, 3, 5]

    def test_merge_nonempty_with_empty(self):
        """Test merging a non-empty list with an empty list."""
        ll1 = LinkedList()
        for i in [2, 4, 6]:
            ll1.append(i)
        ll2 = LinkedList()
        result = merge_sorted_lists(ll1, ll2)
        assert result.to_list() == [2, 4, 6]

    def test_merge_two_sorted_lists(self):
        """Test merging two sorted lists."""
        ll1 = LinkedList()
        for i in [1, 3, 5]:
            ll1.append(i)
        ll2 = LinkedList()
        for i in [2, 4, 6]:
            ll2.append(i)
        result = merge_sorted_lists(ll1, ll2)
        assert result.to_list() == [1, 2, 3, 4, 5, 6]

    def test_merge_overlapping_ranges(self):
        """Test merging lists with overlapping value ranges."""
        ll1 = LinkedList()
        for i in [1, 4, 7]:
            ll1.append(i)
        ll2 = LinkedList()
        for i in [2, 3, 8]:
            ll2.append(i)
        result = merge_sorted_lists(ll1, ll2)
        assert result.to_list() == [1, 2, 3, 4, 7, 8]

    def test_merge_with_duplicates(self):
        """Test merging lists with duplicate values."""
        ll1 = LinkedList()
        for i in [1, 2, 3]:
            ll1.append(i)
        ll2 = LinkedList()
        for i in [2, 3, 4]:
            ll2.append(i)
        result = merge_sorted_lists(ll1, ll2)
        assert result.to_list() == [1, 2, 2, 3, 3, 4]
