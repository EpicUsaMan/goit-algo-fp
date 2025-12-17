"""
Food selection optimization using greedy algorithm and dynamic programming.
"""


def greedy_algorithm(items, budget):
    """
    Select food items to maximize calories within budget using greedy approach.

    This algorithm selects items based on the best calorie-to-cost ratio.

    Args:
        items: Dictionary with food items {name: {"cost": int, "calories": int}}
        budget: Maximum budget available

    Returns:
        dict: Selected items with their quantities and total calories
    """
    items_with_ratio = []
    for name, properties in items.items():
        ratio = properties["calories"] / properties["cost"]
        items_with_ratio.append((name, properties["cost"],
                                properties["calories"], ratio))

    items_with_ratio.sort(key=lambda x: x[3], reverse=True)

    selected_items = {}
    total_cost = 0
    total_calories = 0

    for name, cost, calories, ratio in items_with_ratio:
        if total_cost + cost <= budget:
            quantity = (budget - total_cost) // cost
            if quantity > 0:
                selected_items[name] = quantity
                total_cost += cost * quantity
                total_calories += calories * quantity

    return {
        "items": selected_items,
        "total_cost": total_cost,
        "total_calories": total_calories
    }


def dynamic_programming(items, budget):
    """
    Select food items to maximize calories within budget using dynamic programming.

    This algorithm finds the optimal combination of items.

    Args:
        items: Dictionary with food items {name: {"cost": int, "calories": int}}
        budget: Maximum budget available

    Returns:
        dict: Selected items with their quantities and total calories
    """
    item_list = list(items.items())
    n = len(item_list)

    dp = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        name, properties = item_list[i - 1]
        cost = properties["cost"]
        calories = properties["calories"]

        for w in range(budget + 1):
            dp[i][w] = dp[i - 1][w]

            if cost <= w:
                dp[i][w] = max(dp[i][w], dp[i][w - cost] + calories)

    selected_items = {}
    w = budget
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            name, properties = item_list[i - 1]
            cost = properties["cost"]

            quantity = 0
            while w >= cost and dp[i][w] == dp[i][w - cost] + properties["calories"]:
                quantity += 1
                w -= cost

            if quantity > 0:
                selected_items[name] = quantity

    total_cost = sum(items[name]["cost"] * qty
                     for name, qty in selected_items.items())
    total_calories = dp[n][budget]

    return {
        "items": selected_items,
        "total_cost": total_cost,
        "total_calories": total_calories
    }


def get_sample_items():
    """Get sample food items for demonstration."""
    return {
        "pizza": {"cost": 50, "calories": 300},
        "hamburger": {"cost": 40, "calories": 250},
        "hot-dog": {"cost": 30, "calories": 200},
        "pepsi": {"cost": 10, "calories": 100},
        "cola": {"cost": 15, "calories": 220},
        "potato": {"cost": 25, "calories": 350}
    }
