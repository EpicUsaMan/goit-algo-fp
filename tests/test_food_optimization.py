"""Tests for food optimization algorithms."""

import pytest
from src.utils.food_optimization import (
    greedy_algorithm,
    dynamic_programming,
    get_sample_items
)


class TestGreedyAlgorithm:
    """Test greedy algorithm."""

    def test_zero_budget(self):
        """Test with zero budget."""
        items = get_sample_items()
        result = greedy_algorithm(items, 0)
        assert result["total_cost"] == 0
        assert result["total_calories"] == 0
        assert len(result["items"]) == 0

    def test_insufficient_budget(self):
        """Test with budget less than cheapest item."""
        items = get_sample_items()
        result = greedy_algorithm(items, 5)
        assert result["total_cost"] == 0
        assert len(result["items"]) == 0

    def test_exact_one_item(self):
        """Test with budget for exactly one item."""
        items = {"pizza": {"cost": 50, "calories": 300}}
        result = greedy_algorithm(items, 50)
        assert result["total_cost"] == 50
        assert result["total_calories"] == 300
        assert result["items"]["pizza"] == 1

    def test_sample_items_budget_100(self):
        """Test with sample items and budget 100."""
        items = get_sample_items()
        result = greedy_algorithm(items, 100)
        assert result["total_cost"] <= 100
        assert result["total_calories"] > 0

    def test_sample_items_budget_200(self):
        """Test with sample items and budget 200."""
        items = get_sample_items()
        result = greedy_algorithm(items, 200)
        assert result["total_cost"] <= 200
        assert result["total_calories"] > 0

    def test_large_budget(self):
        """Test with very large budget."""
        items = get_sample_items()
        result = greedy_algorithm(items, 1000)
        assert result["total_cost"] <= 1000
        assert result["total_calories"] > 0

    def test_best_ratio_selection(self):
        """Test that algorithm selects items with best calorie/cost ratio."""
        items = {
            "good": {"cost": 10, "calories": 100},
            "bad": {"cost": 50, "calories": 100}
        }
        result = greedy_algorithm(items, 60)
        assert "good" in result["items"]
        assert result["items"]["good"] >= 1


class TestDynamicProgramming:
    """Test dynamic programming algorithm."""

    def test_zero_budget(self):
        """Test with zero budget."""
        items = get_sample_items()
        result = dynamic_programming(items, 0)
        assert result["total_cost"] == 0
        assert result["total_calories"] == 0
        assert len(result["items"]) == 0

    def test_insufficient_budget(self):
        """Test with budget less than cheapest item."""
        items = get_sample_items()
        result = dynamic_programming(items, 5)
        assert result["total_cost"] <= 5
        assert result["total_calories"] == 0

    def test_exact_one_item(self):
        """Test with budget for exactly one item."""
        items = {"pizza": {"cost": 50, "calories": 300}}
        result = dynamic_programming(items, 50)
        assert result["total_cost"] == 50
        assert result["total_calories"] == 300
        assert result["items"]["pizza"] == 1

    def test_sample_items_budget_100(self):
        """Test with sample items and budget 100."""
        items = get_sample_items()
        result = dynamic_programming(items, 100)
        assert result["total_cost"] <= 100
        assert result["total_calories"] > 0

    def test_sample_items_budget_200(self):
        """Test with sample items and budget 200."""
        items = get_sample_items()
        result = dynamic_programming(items, 200)
        assert result["total_cost"] <= 200
        assert result["total_calories"] > 0

    def test_optimal_selection(self):
        """Test that DP finds optimal solution."""
        items = {
            "item1": {"cost": 10, "calories": 60},
            "item2": {"cost": 20, "calories": 100},
            "item3": {"cost": 30, "calories": 120}
        }
        result = dynamic_programming(items, 50)
        assert result["total_calories"] >= 220

    def test_multiple_quantities(self):
        """Test with items that can be selected multiple times."""
        items = {"cheap": {"cost": 10, "calories": 50}}
        result = dynamic_programming(items, 30)
        assert result["items"]["cheap"] == 3
        assert result["total_calories"] == 150


class TestComparisonGreedyVsDP:
    """Compare greedy and DP algorithms."""

    def test_dp_not_worse_than_greedy(self):
        """Test that DP always finds solution at least as good as greedy."""
        items = get_sample_items()
        budgets = [50, 100, 150, 200]

        for budget in budgets:
            greedy_result = greedy_algorithm(items, budget)
            dp_result = dynamic_programming(items, budget)
            assert dp_result["total_calories"] >= greedy_result["total_calories"]

    def test_both_respect_budget(self):
        """Test that both algorithms respect the budget constraint."""
        items = get_sample_items()
        budget = 100

        greedy_result = greedy_algorithm(items, budget)
        dp_result = dynamic_programming(items, budget)

        assert greedy_result["total_cost"] <= budget
        assert dp_result["total_cost"] <= budget


class TestGetSampleItems:
    """Test get_sample_items function."""

    def test_sample_items_structure(self):
        """Test that sample items have correct structure."""
        items = get_sample_items()
        assert len(items) == 6
        assert "pizza" in items
        assert "hamburger" in items

    def test_sample_items_properties(self):
        """Test that all items have cost and calories."""
        items = get_sample_items()
        for name, props in items.items():
            assert "cost" in props
            assert "calories" in props
            assert props["cost"] > 0
            assert props["calories"] > 0
