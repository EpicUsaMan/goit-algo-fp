"""
Monte Carlo simulation for dice rolling probability analysis.
"""

import random
import matplotlib.pyplot as plt


def simulate_dice_rolls(num_simulations=100000):
    """
    Simulate rolling two dice multiple times and calculate probabilities.

    Args:
        num_simulations: Number of dice roll simulations to perform

    Returns:
        dict: Dictionary with sums as keys and probabilities as values
    """
    sum_counts = {i: 0 for i in range(2, 13)}

    for _ in range(num_simulations):
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)
        dice_sum = dice1 + dice2
        sum_counts[dice_sum] += 1

    probabilities = {s: count / num_simulations
                     for s, count in sum_counts.items()}

    return probabilities


def get_analytical_probabilities():
    """
    Calculate analytical probabilities for two dice sums.

    Returns:
        dict: Dictionary with sums as keys and analytical probabilities
    """
    analytical = {
        2: 1/36,
        3: 2/36,
        4: 3/36,
        5: 4/36,
        6: 5/36,
        7: 6/36,
        8: 5/36,
        9: 4/36,
        10: 3/36,
        11: 2/36,
        12: 1/36
    }
    return analytical


def compare_probabilities(num_simulations=100000):
    """
    Compare Monte Carlo simulation results with analytical probabilities.

    Args:
        num_simulations: Number of simulations to run

    Returns:
        tuple: (monte_carlo_probabilities, analytical_probabilities, differences)
    """
    monte_carlo = simulate_dice_rolls(num_simulations)
    analytical = get_analytical_probabilities()

    differences = {s: abs(monte_carlo[s] - analytical[s])
                   for s in monte_carlo.keys()}

    return monte_carlo, analytical, differences


def print_probability_table(num_simulations=100000):
    """
    Print comparison table of Monte Carlo and analytical probabilities.

    Args:
        num_simulations: Number of simulations to run
    """
    monte_carlo, analytical, differences = compare_probabilities(num_simulations)

    print(f"\nMonte Carlo Simulation Results ({num_simulations:,} rolls)")
    print("=" * 70)
    print(f"{'Sum':<6} {'Monte Carlo':<15} {'Analytical':<15} {'Difference':<15}")
    print("-" * 70)

    for s in sorted(monte_carlo.keys()):
        mc_prob = monte_carlo[s]
        an_prob = analytical[s]
        diff = differences[s]
        print(f"{s:<6} {mc_prob:<15.4%} {an_prob:<15.4%} {diff:<15.6f}")

    print("=" * 70)


def plot_probabilities(num_simulations=100000, save_path=None):
    """
    Create bar chart comparing Monte Carlo and analytical probabilities.

    Args:
        num_simulations: Number of simulations to run
        save_path: Path to save the figure (optional)
    """
    monte_carlo, analytical, _ = compare_probabilities(num_simulations)

    sums = sorted(monte_carlo.keys())
    mc_probs = [monte_carlo[s] for s in sums]
    an_probs = [analytical[s] for s in sums]

    x = range(len(sums))
    width = 0.35

    fig, ax = plt.subplots(figsize=(12, 6))
    bars1 = ax.bar([i - width/2 for i in x], mc_probs, width,
                    label='Monte Carlo', alpha=0.8)
    bars2 = ax.bar([i + width/2 for i in x], an_probs, width,
                    label='Analytical', alpha=0.8)

    ax.set_xlabel('Sum of Two Dice')
    ax.set_ylabel('Probability')
    ax.set_title(f'Dice Roll Probabilities: Monte Carlo ({num_simulations:,} simulations) vs Analytical')
    ax.set_xticks(x)
    ax.set_xticklabels(sums)
    ax.legend()
    ax.grid(axis='y', alpha=0.3)

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')

    plt.show()


def analyze_convergence(simulations_list=None):
    """
    Analyze how Monte Carlo results converge with more simulations.

    Args:
        simulations_list: List of simulation counts to test

    Returns:
        dict: Results for each simulation count
    """
    if simulations_list is None:
        simulations_list = [100, 1000, 10000, 100000, 1000000]

    results = {}
    for num_sims in simulations_list:
        mc, analytical, diff = compare_probabilities(num_sims)
        avg_diff = sum(diff.values()) / len(diff)
        results[num_sims] = {
            'monte_carlo': mc,
            'analytical': analytical,
            'avg_difference': avg_diff
        }

    return results
