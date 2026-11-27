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

def gbfs_count(visited, graph, heuristic, start, goal):
    frontier = [start]
    visited.add(start)
    count = 0
    while frontier:
        current = min(frontier, key=lambda node: heuristic[node])
        frontier.remove(current)
        count = count + 1

        if current == goal:
            return count

        for neighbour in graph[current]:
            if neighbour not in visited and neighbour not in frontier:
                frontier.append(neighbour)
    return count

# Test-case
print(gbfs_count(set(), graph, heuristic, 'A', 'G'))