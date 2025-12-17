"""Tests for Dijkstra's algorithm."""

import pytest
from src.utils.dijkstra import Graph, dijkstra, create_sample_graph


class TestGraph:
    """Test Graph class."""

    def test_create_empty_graph(self):
        """Test creating an empty graph."""
        graph = Graph()
        assert len(graph.vertices) == 0
        assert len(graph.edges) == 0

    def test_add_vertex(self):
        """Test adding a vertex."""
        graph = Graph()
        graph.add_vertex('A')
        assert 'A' in graph.vertices
        assert 'A' in graph.edges

    def test_add_edge(self):
        """Test adding an edge."""
        graph = Graph()
        graph.add_edge('A', 'B', 5)
        assert 'A' in graph.vertices
        assert 'B' in graph.vertices
        assert ('B', 5) in graph.edges['A']

    def test_get_neighbors_existing_vertex(self):
        """Test getting neighbors of an existing vertex."""
        graph = Graph()
        graph.add_edge('A', 'B', 5)
        graph.add_edge('A', 'C', 3)
        neighbors = graph.get_neighbors('A')
        assert len(neighbors) == 2
        assert ('B', 5) in neighbors
        assert ('C', 3) in neighbors

    def test_get_neighbors_nonexistent_vertex(self):
        """Test getting neighbors of a non-existent vertex."""
        graph = Graph()
        neighbors = graph.get_neighbors('Z')
        assert neighbors == []


class TestDijkstra:
    """Test Dijkstra's algorithm."""

    def test_single_vertex(self):
        """Test with a single vertex."""
        graph = Graph()
        graph.add_vertex('A')
        paths = dijkstra(graph, 'A')
        assert paths['A'] == (0, ['A'])

    def test_two_vertices_connected(self):
        """Test with two connected vertices."""
        graph = Graph()
        graph.add_edge('A', 'B', 5)
        paths = dijkstra(graph, 'A')
        assert paths['A'] == (0, ['A'])
        assert paths['B'] == (5, ['A', 'B'])

    def test_three_vertices_linear(self):
        """Test with three vertices in a line."""
        graph = Graph()
        graph.add_edge('A', 'B', 5)
        graph.add_edge('B', 'C', 3)
        paths = dijkstra(graph, 'A')
        assert paths['A'] == (0, ['A'])
        assert paths['B'] == (5, ['A', 'B'])
        assert paths['C'] == (8, ['A', 'B', 'C'])

    def test_shortest_path_selection(self):
        """Test that algorithm selects the shortest path."""
        graph = Graph()
        graph.add_edge('A', 'B', 10)
        graph.add_edge('A', 'C', 3)
        graph.add_edge('C', 'B', 2)
        paths = dijkstra(graph, 'A')
        assert paths['B'][0] == 5
        assert paths['B'][1] == ['A', 'C', 'B']

    def test_unreachable_vertex(self):
        """Test with an unreachable vertex."""
        graph = Graph()
        graph.add_edge('A', 'B', 5)
        graph.add_vertex('C')
        paths = dijkstra(graph, 'A')
        assert paths['C'][0] == float('infinity')
        assert paths['C'][1] == []

    def test_sample_graph(self):
        """Test with the sample graph."""
        graph = create_sample_graph()
        paths = dijkstra(graph, 'A')

        assert paths['A'] == (0, ['A'])
        assert paths['B'][0] == 4
        assert paths['C'][0] == 2
        assert paths['D'][0] == 9
        assert paths['E'][0] == 11
        assert paths['F'][0] == 14

    def test_multiple_start_vertices(self):
        """Test running algorithm from different start vertices."""
        graph = Graph()
        graph.add_edge('A', 'B', 1)
        graph.add_edge('B', 'C', 2)

        paths_from_a = dijkstra(graph, 'A')
        paths_from_b = dijkstra(graph, 'B')

        assert paths_from_a['C'][0] == 3
        assert paths_from_b['C'][0] == 2
        assert paths_from_b['A'][0] == float('infinity')

    def test_graph_with_cycles(self):
        """Test with a graph containing cycles."""
        graph = Graph()
        graph.add_edge('A', 'B', 1)
        graph.add_edge('B', 'C', 2)
        graph.add_edge('C', 'A', 1)

        paths = dijkstra(graph, 'A')
        assert paths['A'] == (0, ['A'])
        assert paths['B'] == (1, ['A', 'B'])
        assert paths['C'] == (3, ['A', 'B', 'C'])
