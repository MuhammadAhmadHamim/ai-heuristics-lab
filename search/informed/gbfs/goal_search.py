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

def gbfs_goal(visited, graph, heuristic, start, goal):
    frontier = [start]
    visited.add(start)
    while frontier:
        current = min(frontier, key=lambda node: heuristic[node])
        frontier.remove(current)
        print(current)

        if current == goal:
            print('Goal found!')
            return

        for neighbour in graph[current]:
            if neighbour not in visited and neighbour not in frontier:
                frontier.append(neighbour)

# Test-case
gbfs_goal(set(), graph, heuristic, 'A', 'G')
