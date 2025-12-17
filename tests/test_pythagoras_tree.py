"""Tests for Pythagoras tree fractal."""

import pytest
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from src.utils.pythagoras_tree import (
    draw_pythagoras_tree,
    show_pythagoras_tree
)


class TestPythagorasTree:
    """Test Pythagoras tree fractal functions."""

    def test_draw_tree_level_zero(self):
        """Test drawing tree with level 0."""
        fig, ax = plt.subplots()
        result_ax = draw_pythagoras_tree(0, ax=ax)
        assert result_ax is not None
        plt.close(fig)

    def test_draw_tree_level_one(self):
        """Test drawing tree with level 1."""
        fig, ax = plt.subplots()
        result_ax = draw_pythagoras_tree(1, ax=ax)
        assert result_ax is not None
        plt.close(fig)

    def test_draw_tree_level_five(self):
        """Test drawing tree with level 5."""
        fig, ax = plt.subplots()
        result_ax = draw_pythagoras_tree(5, ax=ax)
        assert result_ax is not None
        plt.close(fig)

    def test_draw_tree_with_save_path(self, tmp_path):
        """Test saving tree to file."""
        save_file = tmp_path / "test_tree.png"
        fig, ax = plt.subplots()
        draw_pythagoras_tree(3, ax=ax, save_path=str(save_file))
        assert save_file.exists()
        plt.close(fig)

    def test_negative_level(self):
        """Test that negative level is handled."""
        fig, ax = plt.subplots()
        result_ax = draw_pythagoras_tree(-1, ax=ax)
        assert result_ax is not None
        plt.close(fig)

    def test_large_level(self):
        """Test drawing tree with larger recursion level."""
        fig, ax = plt.subplots()
        result_ax = draw_pythagoras_tree(8, ax=ax)
        assert result_ax is not None
        plt.close(fig)
