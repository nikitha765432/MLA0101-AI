import heapq

def greedy(graph, heuristic, start, goal):
    queue = [(heuristic[start], start)]
    visited = set()

    while queue:
        _, city = heapq.heappop(queue)

        if city == goal:
            print("Goal Found:", city)
            return

        if city not in visited:
            visited.add(city)
            print(city, end=" ")

            for neighbour in graph[city]:
                if neighbour not in visited:
                    heapq.heappush(
                        queue, (heuristic[neighbour], neighbour)
                    )


graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['G'],
    'F': ['G'],
    'G': []
}

heuristic = {
    'A': 7,
    'B': 6,
    'C': 4,
    'D': 5,
    'E': 2,
    'F': 3,
    'G': 0
}

print("Greedy Best First Search:")
greedy(graph, heuristic, 'A', 'G')
