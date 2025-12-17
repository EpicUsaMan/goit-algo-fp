"""
Pythagoras Tree fractal visualization using recursion.
"""

import matplotlib.pyplot as plt
import numpy as np


def draw_pythagoras_tree(level, ax=None, save_path=None):
    """
    Draw a Pythagoras Tree fractal using recursion with line segments.

    Args:
        level: Recursion depth (0-12 recommended)
        ax: Matplotlib axes object (optional)
        save_path: Path to save the figure (optional)

    Returns:
        matplotlib.axes.Axes: The axes object with the tree
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=(12, 10))
        ax.set_aspect('equal')
        ax.axis('off')

    start_point = np.array([0, 0])
    end_point = np.array([0, 1])
    initial_angle = np.pi / 2

    _draw_branch(ax, start_point, end_point, initial_angle, level, 0)

    ax.autoscale()
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')

    return ax


def _draw_branch(ax, start, end, angle, level, depth):
    """
    Recursively draw branches of the Pythagoras tree as line segments.

    Args:
        ax: Matplotlib axes object
        start: Starting point of the line
        end: Ending point of the line
        angle: Current angle of the branch in radians
        level: Remaining recursion depth
        depth: Current depth from root
    """
    if level < 0:
        return

    color_intensity = 1 - (depth * 0.08)
    color = (max(0, min(1, color_intensity * 0.8)),
             max(0, min(1, color_intensity * 0.4)),
             max(0, min(1, color_intensity * 0.2)))

    ax.plot([start[0], end[0]], [start[1], end[1]],
            color=color, linewidth=max(0.5, 3 - depth * 0.2))

    if level == 0:
        return

    branch_length = np.linalg.norm(end - start)
    new_length = branch_length / np.sqrt(2)

    left_angle = angle + np.pi / 4
    right_angle = angle - np.pi / 4

    left_end = end + new_length * np.array([np.cos(left_angle), np.sin(left_angle)])
    right_end = end + new_length * np.array([np.cos(right_angle), np.sin(right_angle)])

    _draw_branch(ax, end, left_end, left_angle, level - 1, depth + 1)
    _draw_branch(ax, end, right_end, right_angle, level - 1, depth + 1)


def show_pythagoras_tree(level):
    """
    Display Pythagoras Tree fractal with given recursion level.

    Args:
        level: Recursion depth (0-10 recommended)
    """
    draw_pythagoras_tree(level)
    plt.show()
