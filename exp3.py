#Python code for Breadth First Search traversal as a Uniformed Search Techniques:

from collections import deque

def bfs(graph, start):
    visited = set()
    queue = deque([start])
    
    print(f"BFS starting from vertex {start}")
    
    while queue:
        node = queue.popleft()
        if node not in visited:
            print(f"Visited: {node}")
            visited.add(node)
            queue.extend(graph[node] - visited)

# Example graph (undirected, represented using sets for neighbors)
graph = {
    0: {1, 2},
    1: {0, 3, 4},
    2: {0},
    3: {1},
    4: {1}
}

# Run BFS starting from vertex 0
bfs(graph, 3)