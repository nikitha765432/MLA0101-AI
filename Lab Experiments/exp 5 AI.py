from collections import deque

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

def bfs(start, goal):
    queue = deque([[start]])
    visited = set()

    while queue:
        path = queue.popleft()
        node = path[-1]

        if node == goal:
            return path

        if node not in visited:
            visited.add(node)

            for neighbour in graph[node]:
                if neighbour not in visited:
                    queue.append(path + [neighbour])

    return None


start = input("Enter starting location: ").upper()
goal = input("Enter destination: ").upper()

path = bfs(start, goal)

if path:
    print("Shortest Path:", " -> ".join(path))
    print("Distance:", len(path) - 1)
else:
    print("Path not found")
