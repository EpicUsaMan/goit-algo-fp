"""Tests for Monte Carlo dice simulation."""

import pytest
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from src.utils.monte_carlo_dice import (
    simulate_dice_rolls,
    get_analytical_probabilities,
    compare_probabilities,
    print_probability_table,
    plot_probabilities,
    analyze_convergence
)


class TestSimulateDiceRolls:
    """Test simulate_dice_rolls function."""

    def test_small_simulation(self):
        """Test with small number of simulations."""
        probabilities = simulate_dice_rolls(100)
        assert len(probabilities) == 11
        assert all(2 <= s <= 12 for s in probabilities.keys())
        assert abs(sum(probabilities.values()) - 1.0) < 0.01

    def test_medium_simulation(self):
        """Test with medium number of simulations."""
        probabilities = simulate_dice_rolls(10000)
        assert len(probabilities) == 11
        total_prob = sum(probabilities.values())
        assert abs(total_prob - 1.0) < 0.01

    def test_all_sums_present(self):
        """Test that all possible sums are in results."""
        probabilities = simulate_dice_rolls(1000)
        for s in range(2, 13):
            assert s in probabilities

    def test_probability_range(self):
        """Test that probabilities are in valid range."""
        probabilities = simulate_dice_rolls(1000)
        for prob in probabilities.values():
            assert 0 <= prob <= 1

    def test_most_likely_sum(self):
        """Test that sum 7 has highest probability in large simulation."""
        probabilities = simulate_dice_rolls(100000)
        max_sum = max(probabilities, key=probabilities.get)
        assert max_sum == 7


class TestGetAnalyticalProbabilities:
    """Test get_analytical_probabilities function."""

    def test_all_sums_present(self):
        """Test that all sums from 2 to 12 are present."""
        analytical = get_analytical_probabilities()
        assert len(analytical) == 11
        for s in range(2, 13):
            assert s in analytical

    def test_probabilities_sum_to_one(self):
        """Test that probabilities sum to 1."""
        analytical = get_analytical_probabilities()
        total = sum(analytical.values())
        assert abs(total - 1.0) < 0.0001

    def test_specific_probabilities(self):
        """Test specific known probabilities."""
        analytical = get_analytical_probabilities()
        assert abs(analytical[2] - 1/36) < 0.0001
        assert abs(analytical[7] - 6/36) < 0.0001
        assert abs(analytical[12] - 1/36) < 0.0001

    def test_symmetry(self):
        """Test that probabilities are symmetric around 7."""
        analytical = get_analytical_probabilities()
        for i in range(1, 6):
            assert analytical[7 - i] == analytical[7 + i]


class TestCompareProbabilities:
    """Test compare_probabilities function."""

    def test_returns_three_dicts(self):
        """Test that function returns three dictionaries."""
        mc, analytical, diff = compare_probabilities(1000)
        assert isinstance(mc, dict)
        assert isinstance(analytical, dict)
        assert isinstance(diff, dict)

    def test_same_keys(self):
        """Test that all dicts have same keys."""
        mc, analytical, diff = compare_probabilities(1000)
        assert set(mc.keys()) == set(analytical.keys()) == set(diff.keys())

    def test_differences_positive(self):
        """Test that differences are non-negative."""
        _, _, diff = compare_probabilities(1000)
        for d in diff.values():
            assert d >= 0

    def test_large_simulation_accuracy(self):
        """Test that large simulations are close to analytical."""
        mc, analytical, diff = compare_probabilities(100000)
        avg_diff = sum(diff.values()) / len(diff)
        assert avg_diff < 0.01


class TestPrintProbabilityTable:
    """Test print_probability_table function."""

    def test_prints_output(self, capsys):
        """Test that function prints output."""
        print_probability_table(1000)
        captured = capsys.readouterr()
        assert "Monte Carlo" in captured.out
        assert "Analytical" in captured.out

    def test_prints_all_sums(self, capsys):
        """Test that all sums are printed."""
        print_probability_table(1000)
        captured = capsys.readouterr()
        for s in range(2, 13):
            assert str(s) in captured.out


class TestPlotProbabilities:
    """Test plot_probabilities function."""

    def test_plot_executes(self):
        """Test that plotting function executes without error."""
        plot_probabilities(1000)
        plt.close('all')

    def test_plot_with_save(self, tmp_path):
        """Test saving plot to file."""
        save_file = tmp_path / "dice_plot.png"
        plot_probabilities(1000, save_path=str(save_file))
        assert save_file.exists()
        plt.close('all')

    def test_large_simulation_plot(self):
        """Test plotting with large simulation."""
        plot_probabilities(10000)
        plt.close('all')


class TestAnalyzeConvergence:
    """Test analyze_convergence function."""

    def test_default_simulations(self):
        """Test with default simulation list."""
        results = analyze_convergence()
        assert len(results) == 5
        assert 100 in results
        assert 1000000 in results

    def test_custom_simulations(self):
        """Test with custom simulation list."""
        simulations = [100, 500, 1000]
        results = analyze_convergence(simulations)
        assert len(results) == 3
        for num_sims in simulations:
            assert num_sims in results

    def test_convergence_improvement(self):
        """Test that accuracy improves with more simulations."""
        simulations = [1000, 10000, 100000]
        results = analyze_convergence(simulations)

        diffs = [results[n]['avg_difference'] for n in simulations]
        assert diffs[2] < diffs[0]

    def test_result_structure(self):
        """Test structure of results."""
        results = analyze_convergence([1000])
        result = results[1000]
        assert 'monte_carlo' in result
        assert 'analytical' in result
        assert 'avg_difference' in result
