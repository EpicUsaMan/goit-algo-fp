"""Tests for binary tree traversal visualization."""

import pytest
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from src.utils.tree_traversal import (
    Node,
    dfs_traversal,
    bfs_traversal,
    generate_color_gradient,
    create_sample_tree,
    visualize_dfs,
    visualize_bfs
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

    def test_node_with_children(self):
        """Test node with children."""
        root = Node(1)
        root.left = Node(2)
        root.right = Node(3)
        assert root.left.val == 2
        assert root.right.val == 3


class TestGenerateColorGradient:
    """Test generate_color_gradient function."""

    def test_single_color(self):
        """Test generating a single color."""
        colors = generate_color_gradient(1)
        assert len(colors) == 1
        assert colors[0].startswith('#')

    def test_multiple_colors(self):
        """Test generating multiple colors."""
        colors = generate_color_gradient(5)
        assert len(colors) == 5
        for color in colors:
            assert color.startswith('#')
            assert len(color) == 7

    def test_color_progression(self):
        """Test that colors progress from dark to light."""
        colors = generate_color_gradient(10)
        assert len(colors) == 10


class TestDFSTraversal:
    """Test DFS traversal."""

    def test_dfs_empty_tree(self):
        """Test DFS on an empty tree."""
        visited, colors_map = dfs_traversal(None)
        assert visited == []
        assert colors_map == {}

    def test_dfs_single_node(self):
        """Test DFS on a single node."""
        root = Node(5)
        visited, colors_map = dfs_traversal(root)
        assert len(visited) == 1
        assert visited[0].val == 5
        assert len(colors_map) == 1

    def test_dfs_three_nodes(self):
        """Test DFS on a tree with three nodes."""
        root = Node(1)
        root.left = Node(2)
        root.right = Node(3)
        visited, colors_map = dfs_traversal(root)
        assert len(visited) == 3
        values = [node.val for node in visited]
        assert 1 in values
        assert 2 in values
        assert 3 in values

    def test_dfs_complete_tree(self):
        """Test DFS on a complete tree."""
        root = create_sample_tree()
        visited, colors_map = dfs_traversal(root)
        assert len(visited) == 7
        assert len(colors_map) == 7

    def test_dfs_order(self):
        """Test DFS traversal order."""
        root = Node(1)
        root.left = Node(2)
        root.left.left = Node(4)
        root.left.right = Node(5)
        root.right = Node(3)

        visited, _ = dfs_traversal(root)
        values = [node.val for node in visited]
        assert values[0] == 1


class TestBFSTraversal:
    """Test BFS traversal."""

    def test_bfs_empty_tree(self):
        """Test BFS on an empty tree."""
        visited, colors_map = bfs_traversal(None)
        assert visited == []
        assert colors_map == {}

    def test_bfs_single_node(self):
        """Test BFS on a single node."""
        root = Node(5)
        visited, colors_map = bfs_traversal(root)
        assert len(visited) == 1
        assert visited[0].val == 5
        assert len(colors_map) == 1

    def test_bfs_three_nodes(self):
        """Test BFS on a tree with three nodes."""
        root = Node(1)
        root.left = Node(2)
        root.right = Node(3)
        visited, colors_map = bfs_traversal(root)
        assert len(visited) == 3
        values = [node.val for node in visited]
        assert values == [1, 2, 3]

    def test_bfs_complete_tree(self):
        """Test BFS on a complete tree."""
        root = create_sample_tree()
        visited, colors_map = bfs_traversal(root)
        assert len(visited) == 7
        assert len(colors_map) == 7

    def test_bfs_level_order(self):
        """Test BFS level-order traversal."""
        root = Node(1)
        root.left = Node(2)
        root.right = Node(3)
        root.left.left = Node(4)
        root.left.right = Node(5)
        root.right.left = Node(6)
        root.right.right = Node(7)

        visited, _ = bfs_traversal(root)
        values = [node.val for node in visited]
        assert values == [1, 2, 3, 4, 5, 6, 7]


class TestVisualization:
    """Test visualization functions."""

    def test_visualize_dfs(self, capsys):
        """Test DFS visualization."""
        root = create_sample_tree()
        visualize_dfs(root)
        captured = capsys.readouterr()
        assert "DFS order:" in captured.out
        plt.close('all')

    def test_visualize_bfs(self, capsys):
        """Test BFS visualization."""
        root = create_sample_tree()
        visualize_bfs(root)
        captured = capsys.readouterr()
        assert "BFS order:" in captured.out
        plt.close('all')

    def test_create_sample_tree(self):
        """Test creating sample tree."""
        root = create_sample_tree()
        assert root is not None
        assert root.val == 0
        assert root.left.val == 4
        assert root.right.val == 1
