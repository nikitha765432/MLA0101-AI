import heapq

def ucs(graph, start, goal):
    queue = [(0, start)]
    visited = set()

    while queue:
        cost, city = heapq.heappop(queue)

        if city == goal:
            return cost

        if city not in visited:
            visited.add(city)

            for neighbour, distance in graph[city]:
                if neighbour not in visited:
                    heapq.heappush(queue, (cost + distance, neighbour))

    return -1


graph = {
    'A': [('B', 2), ('C', 4)],
    'B': [('D', 7), ('E', 3)],
    'C': [('E', 1)],
    'D': [],
    'E': [('D', 2)]
}

cost = ucs(graph, 'A', 'D')

print("Minimum Cost:", cost)
