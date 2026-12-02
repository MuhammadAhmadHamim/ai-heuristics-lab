graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': ['G'],
    'E': ['G'],
    'F': ['G'],
    'G': []
}

heuristic = {
    'A': 7,
    'B': 5,
    'C': 3,
    'D': 4,
    'E': 2,
    'F': 1,
    'G': 0
}

def gbfs_path(visited, graph, heuristic, start, goal):
    frontier = [start]
    visited.add(start)
    parent = {start: None}
    while frontier:
        current = min(frontier, key=lambda node: heuristic[node]) # Using min function with lambda function in key so as to extract the node with least heuristic value
        frontier.remove(current)

        if current == goal:
            path = []
            while current is not None:
                path.append(current)
                current = parent[current]

            path.reverse()
            return path

        for neighbour in graph[current]:
            if neighbour not in visited and neighbour not in frontier:
                parent[neighbour] = current
                frontier.append(neighbour)
    return None

# Test-case
print(gbfs_path(set(), graph, heuristic, 'A', 'G'))