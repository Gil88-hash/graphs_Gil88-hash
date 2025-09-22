
import heapq


def dijkstra(graph, start):
    
    # initialize distances and paths

    distances = {start: 0}
    paths = {start: [start]}
    visited = set()
    
    pq = [(0, start)]
    
    while pq:
        current_dist, u = heapq.heappop(pq)
        
        if u in visited:
            continue
            
        visited.add(u)
        
        # check all neighbors

        if u in graph:
            for v, weight in graph[u].items():
                if v not in visited:
                    new_dist = current_dist + weight
                    
                    if v not in distances or new_dist < distances[v]:
                        distances[v] = new_dist
                        paths[v] = paths[u] + [v]
                        heapq.heappush(pq, (new_dist, v))
    
    return distances, paths