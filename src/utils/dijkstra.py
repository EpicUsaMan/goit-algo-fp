"""
Dijkstra's algorithm implementation using binary heap for finding shortest paths.
"""

import heapq
from typing import Dict, List, Tuple


class Graph:
    """Weighted graph representation using adjacency list."""

    def __init__(self):
        self.vertices = set()
        self.edges = {}

    def add_vertex(self, vertex):
        """Add a vertex to the graph."""
        self.vertices.add(vertex)
        if vertex not in self.edges:
            self.edges[vertex] = []

    def add_edge(self, from_vertex, to_vertex, weight):
        """Add a weighted edge to the graph."""
        self.add_vertex(from_vertex)
        self.add_vertex(to_vertex)
        self.edges[from_vertex].append((to_vertex, weight))

    def get_neighbors(self, vertex):
        """Get neighbors of a vertex with their edge weights."""
        return self.edges.get(vertex, [])


def dijkstra(graph, start_vertex):
    """
    Find shortest paths from start vertex to all other vertices using Dijkstra's algorithm.

    Args:
        graph: Graph object
        start_vertex: Starting vertex for path finding

    Returns:
        dict: Dictionary with vertices as keys and tuples (distance, path) as values
    """
    distances = {vertex: float('infinity') for vertex in graph.vertices}
    distances[start_vertex] = 0

    predecessors = {vertex: None for vertex in graph.vertices}

    priority_queue = [(0, start_vertex)]

    visited = set()

    while priority_queue:
        current_distance, current_vertex = heapq.heappop(priority_queue)

        if current_vertex in visited:
            continue

        visited.add(current_vertex)

        if current_distance > distances[current_vertex]:
            continue

        for neighbor, weight in graph.get_neighbors(current_vertex):
            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                predecessors[neighbor] = current_vertex
                heapq.heappush(priority_queue, (distance, neighbor))

    paths = {}
    for vertex in graph.vertices:
        path = _reconstruct_path(predecessors, start_vertex, vertex)
        paths[vertex] = (distances[vertex], path)

    return paths


def _reconstruct_path(predecessors, start, end):
    """Reconstruct path from start to end vertex using predecessors."""
    path = []
    current = end

    while current is not None:
        path.append(current)
        if current == start:
            break
        current = predecessors[current]

    if path[-1] != start:
        return []

    return list(reversed(path))


def create_sample_graph():
    """Create a sample weighted graph for demonstration."""
    graph = Graph()

    graph.add_edge('A', 'B', 4)
    graph.add_edge('A', 'C', 2)
    graph.add_edge('B', 'C', 1)
    graph.add_edge('B', 'D', 5)
    graph.add_edge('C', 'D', 8)
    graph.add_edge('C', 'E', 10)
    graph.add_edge('D', 'E', 2)
    graph.add_edge('D', 'F', 6)
    graph.add_edge('E', 'F', 3)

    return graph
