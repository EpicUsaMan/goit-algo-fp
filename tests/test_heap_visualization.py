"""Tests for binary heap visualization."""

import pytest
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from src.utils.heap_visualization import (
    Node,
    heap_to_tree,
    visualize_heap,
    add_edges
)


class TestNode:
    """Test Node class."""

    def test_create_node(self):
        """Test creating a node."""
        node = Node(5)
        assert node.val == 5
        assert node.color == "skyblue"
        assert node.left is None
        assert node.right is None
        assert node.id is not None

    def test_create_node_with_custom_color(self):
        """Test creating a node with custom color."""
        node = Node(10, color="red")
        assert node.val == 10
        assert node.color == "red"


class TestHeapToTree:
    """Test heap_to_tree function."""

    def test_empty_heap(self):
        """Test converting an empty heap."""
        root = heap_to_tree([])
        assert root is None

    def test_single_element_heap(self):
        """Test converting a heap with one element."""
        root = heap_to_tree([10])
        assert root.val == 10
        assert root.left is None
        assert root.right is None

    def test_three_element_heap(self):
        """Test converting a heap with three elements."""
        root = heap_to_tree([10, 5, 3])
        assert root.val == 10
        assert root.left.val == 5
        assert root.right.val == 3

    def test_seven_element_heap(self):
        """Test converting a complete binary heap."""
        root = heap_to_tree([10, 8, 6, 4, 2, 1, 3])
        assert root.val == 10
        assert root.left.val == 8
        assert root.right.val == 6
        assert root.left.left.val == 4
        assert root.left.right.val == 2
        assert root.right.left.val == 1
        assert root.right.right.val == 3

    def test_partial_heap(self):
        """Test converting a partial heap (not complete)."""
        root = heap_to_tree([10, 5, 3, 2])
        assert root.val == 10
        assert root.left.val == 5
        assert root.right.val == 3
        assert root.left.left.val == 2
        assert root.left.right is None


class TestVisualizeHeap:
    """Test visualize_heap function."""

    def test_visualize_empty_heap(self, capsys):
        """Test visualizing an empty heap."""
        visualize_heap([])
        captured = capsys.readouterr()
        assert "Empty heap" in captured.out

    def test_visualize_single_element(self):
        """Test visualizing a heap with one element."""
        visualize_heap([10])
        plt.close('all')

    def test_visualize_multiple_elements(self):
        """Test visualizing a heap with multiple elements."""
        visualize_heap([10, 8, 6, 4, 2])
        plt.close('all')

    def test_visualize_with_save_path(self, tmp_path):
        """Test saving heap visualization to file."""
        save_file = tmp_path / "heap.png"
        visualize_heap([10, 8, 6], save_path=str(save_file))
        assert save_file.exists()
        plt.close('all')
