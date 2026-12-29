environment = {
    "Observability": "Partially Observable",
    "Determinism": "Stochastic",
    "Task": "Sequential",
    "Environment": "Dynamic",
    "State Space": "Continuous and Discrete",
    "Agents": "Multi-Agent"
}
print("Hospital Environment Classification")
for key, value in environment.items():
    print(key, ":", value)
routes = {
    "Route A": (10, 5, 8),
    "Route B": (15, 3, 2),
    "Route C": (12, 4, 5)
}
time_weight = 0.4
energy_weight = 0.2
risk_weight = 0.4
print("\nRoute Evaluation")
best_route = None
minimum_cost = float('inf')
for route, values in routes.items():
    time, energy, risk = values
    if risk > 5:
        print(route, "- Rejected due to high risk")
        continue
    cost = (time_weight * time +
            energy_weight * energy +
            risk_weight * risk)
    print(route, "Cost:", round(cost, 2))
    if cost < minimum_cost:
        minimum_cost = cost
        best_route = route
print("\nSelected Route:", best_route)
