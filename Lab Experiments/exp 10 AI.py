import heapq

def astar(graph, heuristic, start, goal):
    queue = [(heuristic[start], 0, start)]
    visited = set()

    while queue:
        f, cost, city = heapq.heappop(queue)

        if city == goal:
            print("Goal Found:", city)
            print("Total Cost:", cost)
            return

        if city not in visited:
            visited.add(city)
            print(city, end=" ")

            for neighbour, distance in graph[city]:
                if neighbour not in visited:
                    new_cost = cost + distance
                    f = new_cost + heuristic[neighbour]

                    heapq.heappush(
                        queue, (f, new_cost, neighbour)
                    )

graph = {
    'A': [('B', 2), ('C', 4)],
    'B': [('D', 3), ('E', 5)],
    'C': [('F', 2)],
    'D': [('G', 4)],
    'E': [('G', 2)],
    'F': [('G', 3)],
    'G': []
}

heuristic = {
    'A': 7,
    'B': 5,
    'C': 4,
    'D': 4,
    'E': 2,
    'F': 3,
    'G': 0
}

print("A* Search:")
astar(graph, heuristic, 'A', 'G')
