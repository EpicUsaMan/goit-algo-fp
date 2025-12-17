# Algorithm Homework - Final Project

![Coverage](coverage.svg)

This repository contains implementations of various data structures and algorithms as part of the final homework assignment.

## Requirements

- Python 3.8 or higher
- Virtual environment (recommended)

## Installation

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Tasks Overview

### Task 1: Linked List Operations

Implementation of a singly linked list with the following operations:
- **Reverse**: Reverse a linked list by changing node references
- **Sort**: Sort a linked list using merge sort algorithm
- **Merge**: Merge two sorted linked lists into one sorted list

**Usage Example:**

```python
from src.utils.linked_list import LinkedList, reverse_linked_list, merge_sort_linked_list, merge_sorted_lists

# Create and populate a linked list
ll = LinkedList()
for val in [3, 1, 4, 1, 5]:
    ll.append(val)

print(f"Original: {ll}")  # Output: 3 -> 1 -> 4 -> 1 -> 5

# Reverse the list
reverse_linked_list(ll)
print(f"Reversed: {ll}")  # Output: 5 -> 1 -> 4 -> 1 -> 3

# Sort the list
ll2 = LinkedList()
for val in [3, 1, 4, 1, 5]:
    ll2.append(val)
merge_sort_linked_list(ll2)
print(f"Sorted: {ll2}")  # Output: 1 -> 1 -> 3 -> 4 -> 5

# Merge two sorted lists
ll3 = LinkedList()
ll4 = LinkedList()
for val in [1, 3, 5]:
    ll3.append(val)
for val in [2, 4, 6]:
    ll4.append(val)
merged = merge_sorted_lists(ll3, ll4)
print(f"Merged: {merged}")  # Output: 1 -> 2 -> 3 -> 4 -> 5 -> 6
```

### Task 2: Pythagoras Tree Fractal

Recursive implementation of the Pythagoras Tree fractal visualization.

**Usage Example:**

```python
from src.utils.pythagoras_tree import draw_pythagoras_tree, show_pythagoras_tree

# Display Pythagoras tree with recursion level 5
show_pythagoras_tree(level=5)

# Save to file
draw_pythagoras_tree(level=7, save_path="pythagoras_tree.png")
```

### Task 3: Dijkstra's Algorithm

Implementation of Dijkstra's shortest path algorithm using a binary heap for optimization.

**Usage Example:**

```python
from src.utils.dijkstra import Graph, dijkstra, create_sample_graph

# Create a graph
graph = Graph()
graph.add_edge('A', 'B', 4)
graph.add_edge('A', 'C', 2)
graph.add_edge('B', 'C', 1)
graph.add_edge('B', 'D', 5)
graph.add_edge('C', 'D', 8)
graph.add_edge('D', 'E', 2)

# Find shortest paths from vertex 'A'
paths = dijkstra(graph, 'A')

for vertex, (distance, path) in paths.items():
    print(f"A -> {vertex}: distance = {distance}, path = {' -> '.join(path)}")
# Output:
# A -> A: distance = 0, path = A
# A -> B: distance = 3, path = A -> C -> B
# A -> C: distance = 2, path = A -> C
# A -> D: distance = 8, path = A -> C -> B -> D
# A -> E: distance = 10, path = A -> C -> B -> D -> E
```

### Task 4: Binary Heap Visualization

Visualization of binary heap data structure as a tree.

**Usage Example:**

```python
from src.utils.heap_visualization import visualize_heap
import heapq

# Create a min heap
heap = [10, 5, 3, 2, 1, 8, 6]
heapq.heapify(heap)

# Visualize the heap
visualize_heap(heap)

# Save to file
visualize_heap(heap, save_path="heap.png")
```

### Task 5: Binary Tree Traversal Visualization

Visualization of Depth-First Search (DFS) and Breadth-First Search (BFS) traversals using stack and queue.
Colors change from dark to light showing the order of node visits.

**Usage Example:**

```python
from src.utils.tree_traversal import Node, visualize_dfs, visualize_bfs, create_sample_tree

# Create a binary tree
root = create_sample_tree()

# Visualize DFS traversal
visualize_dfs(root)

# Visualize BFS traversal
visualize_bfs(root)

# Create custom tree
custom_root = Node(1)
custom_root.left = Node(2)
custom_root.right = Node(3)
custom_root.left.left = Node(4)
custom_root.left.right = Node(5)

visualize_dfs(custom_root, save_path="dfs_traversal.png")
visualize_bfs(custom_root, save_path="bfs_traversal.png")
```

### Task 6: Greedy Algorithm and Dynamic Programming

Food selection optimization using two approaches:
- **Greedy Algorithm**: Selects items with best calorie-to-cost ratio
- **Dynamic Programming**: Finds optimal combination for maximum calories

**Usage Example:**

```python
from src.utils.food_optimization import greedy_algorithm, dynamic_programming, get_sample_items

items = get_sample_items()
budget = 100

# Greedy approach
greedy_result = greedy_algorithm(items, budget)
print("Greedy Algorithm:")
print(f"Items: {greedy_result['items']}")
print(f"Total cost: {greedy_result['total_cost']}")
print(f"Total calories: {greedy_result['total_calories']}")

# Dynamic programming approach
dp_result = dynamic_programming(items, budget)
print("\nDynamic Programming:")
print(f"Items: {dp_result['items']}")
print(f"Total cost: {dp_result['total_cost']}")
print(f"Total calories: {dp_result['total_calories']}")
```

### Task 7: Monte Carlo Dice Simulation

Simulation of dice rolls to calculate probabilities using the Monte Carlo method.
Compares simulation results with analytical probabilities.

**Usage Example:**

```python
from src.utils.monte_carlo_dice import (
    simulate_dice_rolls,
    print_probability_table,
    plot_probabilities,
    compare_probabilities
)

# Simulate 100,000 dice rolls
probabilities = simulate_dice_rolls(100000)

# Print comparison table
print_probability_table(100000)

# Create visualization
plot_probabilities(100000, save_path="dice_probabilities.png")

# Compare with analytical results
monte_carlo, analytical, differences = compare_probabilities(100000)
print(f"\nAverage difference: {sum(differences.values()) / len(differences):.6f}")
```

## Running Tests

```bash
# Run all tests
pytest

# Run tests with coverage
pytest --cov=src --cov-report=html

# Generate coverage badge
coverage-badge -o coverage.svg
```

## Project Structure

```
.
├── src/
│   └── utils/
│       ├── __init__.py
│       ├── linked_list.py          # Task 1: Linked list operations
│       ├── pythagoras_tree.py      # Task 2: Pythagoras tree fractal
│       ├── dijkstra.py             # Task 3: Dijkstra's algorithm
│       ├── heap_visualization.py   # Task 4: Heap visualization
│       ├── tree_traversal.py       # Task 5: Tree traversal
│       ├── food_optimization.py    # Task 6: Greedy & DP algorithms
│       └── monte_carlo_dice.py     # Task 7: Monte Carlo simulation
├── tests/
│   ├── __init__.py
│   ├── test_linked_list.py
│   ├── test_pythagoras_tree.py
│   ├── test_dijkstra.py
│   ├── test_heap_visualization.py
│   ├── test_tree_traversal.py
│   ├── test_food_optimization.py
│   └── test_monte_carlo_dice.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Module Documentation

### linked_list.py

- `LinkedList` - Singly linked list class
- `reverse_linked_list(linked_list)` - Reverse a linked list
- `merge_sort_linked_list(linked_list)` - Sort using merge sort
- `merge_sorted_lists(list1, list2)` - Merge two sorted lists

### pythagoras_tree.py

- `draw_pythagoras_tree(level, ax, save_path)` - Draw fractal tree
- `show_pythagoras_tree(level)` - Display fractal tree

### dijkstra.py

- `Graph` - Weighted graph class
- `dijkstra(graph, start_vertex)` - Find shortest paths
- `create_sample_graph()` - Create demo graph

### heap_visualization.py

- `visualize_heap(heap_array, save_path)` - Visualize binary heap
- `heap_to_tree(heap_array)` - Convert heap array to tree

### tree_traversal.py

- `dfs_traversal(root)` - Depth-first search using stack
- `bfs_traversal(root)` - Breadth-first search using queue
- `visualize_dfs(root, save_path)` - Visualize DFS with colors
- `visualize_bfs(root, save_path)` - Visualize BFS with colors

### food_optimization.py

- `greedy_algorithm(items, budget)` - Greedy food selection
- `dynamic_programming(items, budget)` - DP food selection
- `get_sample_items()` - Get sample food items

### monte_carlo_dice.py

- `simulate_dice_rolls(num_simulations)` - Simulate dice rolls
- `get_analytical_probabilities()` - Get analytical probabilities
- `compare_probabilities(num_simulations)` - Compare methods
- `print_probability_table(num_simulations)` - Print comparison table
- `plot_probabilities(num_simulations, save_path)` - Plot probabilities

## License

Educational project for algorithm learning.
