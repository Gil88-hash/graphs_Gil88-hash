# graphs_Gil88_hash

## Overview

This is a Python library that implements Dijkstra's shortest path algorithm for graphs.


## What is the library about?

This Python library provides an implementation of Dijkstra's algorithm, which finds the shortest path between vertices in a weighted graph. It's useful for solving problems like finding the shortest route between cities, steering network traffic, and other path-finding applications.

## How to Install it

# from source:
```bash
git clone https://github.com/Gil88-hash/graphs_Gil88-hash.git
cd graphs_Gil88-hash
pip install -e .
```
# Note
If `pip` doesn't work, try `pip3` or `python -m pip install -e .`

## How to use it

 Basic usage:
```python
from graphs_Gil88_hash import sp

# Create your graph as a dictionary
graph = {
    0: {1: 4, 2: 2},
    1: {2: 1, 3: 5},
    2: {3: 8, 4: 10},
    3: {4: 2}
}

# Finding shortest paths from vertex 0
distances, paths = sp.dijkstra(graph, 0)

print(f"Shortest distance to vertex 3: {distances[3]}")
print(f"Shortest path to vertex 3: {paths[3]}")
```

# Reading from a file:
If you have a graph file with this format:
```
# header line
0 1 4
0 2 2
1 2 1
1 3 5
```

you can use it like this:
```python
from graphs_Gil88_hash import sp
import sys

graph = {}
with open(sys.argv[1], 'rt') as f:
    f.readline() # skip first line
    for line in f:
        line = line.strip()
        s, d, w = line.split()
        s = int(s)
        d = int(d)
        w = int(w)
        if s not in graph:
            graph[s] = {}
        graph[s][d] = w

s = 0
dist, path = sp.dijkstra(graph, s)
print(f'Shortest distances from {s}:')
print(dist)
for d in path: 
    print(f'spf to {d}: {path[d]}')
```

# What does dijkstra() return?

The dijkstra function returns the following two:
- distances: a dictionary showing the shortest distance from start to each vertex.
- paths: a dictionary showing the actual shortest path from start to each vertex.