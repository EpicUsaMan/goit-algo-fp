"""
Binary tree traversal visualization with DFS and BFS using stack and queue.
"""

import uuid
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque


class Node:
    """Node class for binary tree."""

    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    """Add edges and nodes to the graph recursively."""
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph


def draw_tree(tree_root, colors_map=None, save_path=None):
    """
    Visualize binary tree with custom colors.

    Args:
        tree_root: Root node of the tree
        colors_map: Dictionary mapping node IDs to colors
        save_path: Path to save the figure (optional)
    """
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    if colors_map:
        colors = [colors_map.get(node[0], node[1]['color'])
                  for node in tree.nodes(data=True)]
    else:
        colors = [node[1]['color'] for node in tree.nodes(data=True)]

    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(10, 6))
    nx.draw(tree, pos=pos, arrows=False,
            node_size=2500, node_color=colors, with_labels=False)

    # Draw labels with appropriate font colors based on background darkness
    for node_id, (x, y) in pos.items():
        node_color = colors_map.get(node_id, 'skyblue') if colors_map else 'skyblue'
        luminance = _calculate_luminance(node_color)
        font_color = 'white' if luminance < 0.5 else 'black'
        plt.text(x, y, labels[node_id],
                horizontalalignment='center',
                verticalalignment='center',
                fontsize=12,
                fontweight='bold',
                color=font_color)

    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')

    plt.show()


def _calculate_luminance(color):
    """
    Calculate relative luminance of a color to determine if text should be light or dark.

    Args:
        color: Hex color string (e.g., '#1a0f32')

    Returns:
        float: Relative luminance value between 0 and 1
    """
    if color.startswith('#'):
        color = color[1:]

    r = int(color[0:2], 16) / 255.0
    g = int(color[2:4], 16) / 255.0
    b = int(color[4:6], 16) / 255.0

    # Calculate relative luminance using standard weights
    luminance = 0.299 * r + 0.587 * g + 0.114 * b
    return luminance


def generate_color_gradient(n):
    """
    Generate color gradient from dark to light.

    Args:
        n: Number of colors to generate

    Returns:
        list: List of RGB hex colors
    """
    colors = []
    for i in range(n):
        intensity = int(15 + (240 * i / max(n - 1, 1)))
        color = f'#{intensity:02x}{intensity//2:02x}{min(intensity+50, 255):02x}'
        colors.append(color)
    return colors


def dfs_traversal(root):
    """
    Perform DFS traversal using stack (non-recursive).

    Args:
        root: Root node of the tree

    Returns:
        tuple: (list of nodes in order, dict mapping node IDs to colors)
    """
    if not root:
        return [], {}

    stack = [root]
    visited = []
    visited_set = set()

    while stack:
        node = stack.pop()

        if node.id not in visited_set:
            visited.append(node)
            visited_set.add(node.id)

            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)

    colors = generate_color_gradient(len(visited))
    colors_map = {node.id: colors[i] for i, node in enumerate(visited)}

    return visited, colors_map


def bfs_traversal(root):
    """
    Perform BFS traversal using queue (non-recursive).

    Args:
        root: Root node of the tree

    Returns:
        tuple: (list of nodes in order, dict mapping node IDs to colors)
    """
    if not root:
        return [], {}

    queue = deque([root])
    visited = []
    visited_set = set()

    while queue:
        node = queue.popleft()

        if node.id not in visited_set:
            visited.append(node)
            visited_set.add(node.id)

            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

    colors = generate_color_gradient(len(visited))
    colors_map = {node.id: colors[i] for i, node in enumerate(visited)}

    return visited, colors_map


def visualize_dfs(root, save_path=None):
    """
    Visualize DFS traversal with color gradient.

    Args:
        root: Root node of the tree
        save_path: Path to save the figure (optional)
    """
    visited, colors_map = dfs_traversal(root)
    print(f"DFS order: {[node.val for node in visited]}")
    draw_tree(root, colors_map, save_path)


def visualize_bfs(root, save_path=None):
    """
    Visualize BFS traversal with color gradient.

    Args:
        root: Root node of the tree
        save_path: Path to save the figure (optional)
    """
    visited, colors_map = bfs_traversal(root)
    print(f"BFS order: {[node.val for node in visited]}")
    draw_tree(root, colors_map, save_path)


def create_sample_tree():
    """Create a sample binary tree for demonstration."""
    root = Node(0)
    root.left = Node(4)
    root.left.left = Node(5)
    root.left.right = Node(10)
    root.right = Node(1)
    root.right.left = Node(3)
    root.right.right = Node(2)
    return root
