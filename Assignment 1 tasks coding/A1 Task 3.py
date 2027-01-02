def select_route(routes, emergency=False):
    if emergency:
        weights = (0.6, 0.1, 0.3)
    else:
        weights = (0.4, 0.2, 0.4)
    best_route = None
    minimum_cost = float('inf')
    for route, (time, energy, risk) in routes.items():
        if risk > 5:
            print(route, "- Rejected (Unsafe)")
            continue
        cost = (weights[0] * time +
                weights[1] * energy +
                weights[2] * risk)
        print(route, "- Cost:", round(cost, 2))
        if cost < minimum_cost:
            minimum_cost = cost
            best_route = route
    return best_route
print("BLOCKED CORRIDOR")
routes = {
    "Route A": (12, 4, 2),
    "Route B": (8, 3, 8),
    "Route C": (15, 5, 1)
}
print("Selected:", select_route(routes))
print("\nUNCERTAIN ELEVATOR")
routes = {
    "Unverified Elevator": (6, 2, 8),
    "Wait and Verify": (10, 1, 1),
    "Alternative Corridor": (14, 4, 2)
}
print("Selected:", select_route(routes))
print("\nURGENT DELIVERY")
routes = {
    "Route A": (5, 3, 7),
    "Route B": (8, 4, 2),
    "Route C": (10, 2, 1)
}
print("Selected:", select_route(routes, emergency=True))
