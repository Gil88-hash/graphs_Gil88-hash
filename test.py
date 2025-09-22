
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from graphs_Gil88_hash import sp


def test_dijkstra():
    print("Testing Dijkstra's algorithm...")
    
    graph = {
        0: {1: 4, 2: 2},
        1: {2: 1, 3: 5},
        2: {3: 8, 4: 10},
        3: {4: 2}
    }
    
    distances, paths = sp.dijkstra(graph, 0)
    
    print(f"Distances from vertex 0: {distances}")
    print("Shortest paths:")
    for vertex in paths:
        print(f"  To vertex {vertex}: {paths[vertex]}")
    
    # to verify some expected results

    expected_distances = {0: 0, 1: 4, 2: 2, 3: 9, 4: 11}
    for vertex in expected_distances:
        if vertex in distances:
            assert distances[vertex] == expected_distances[vertex], \
                f"Expected distance to {vertex}: {expected_distances[vertex]}, got {distances[vertex]}"
    
    print("Dijkstra's algorithm test passed!")
    print()


def test_assignment_example():
    """Test with the exact example from the assignment."""
    print("Testing assignment example...")
    
    graph = {
        0: {1: 4, 2: 2},
        1: {2: 1, 3: 5},
        2: {3: 8, 4: 10},
        3: {4: 2}
    }
    
    s = 0
    dist, path = sp.dijkstra(graph, s)
    
    print(f'Shortest distances from {s}:')
    print(dist)
    for d in path: 
        print(f'spf to {d}: {path[d]}')
    
    print("Assignment example test passed!")
    print()


def main():
    """Run all tests."""
    print("Running tests for graphs_Gil88_hash package...\n")
    
    try:
        test_dijkstra()
        test_assignment_example()
        
        print("All tests passed successfully!")
        print("Your package is ready for submission!")
        
    except Exception as e:
        print(f" Test failed: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()