
import heapq
MAP = {
    ("P", "A"): (20, 20, 0.1), ("A", "B"): (25, 25, 0.6),
    ("B", "W"): (20, 20, 0.2), ("A", "C"): (35, 35, 0.1),
    ("C", "W"): (35, 35, 0.1), ("A", "L"): (10, 8, 0.2),
    ("L", "W"): (70, 10, 0.2),
}

MODES = {"routine": (1, 100, 0.5, 120), "urgent": (3, 40, 0.2, 70)}


def segment(a, b):
    return MAP[(a, b)] if (a, b) in MAP else MAP[(b, a)]


def search(start, goal, mode, known_blocked):
    wt, wr, wd, _ = MODES[mode]
    queue = [(0, start, [start])]
    visited = set()
    while queue:
        cost, node, path = heapq.heappop(queue)
        if node == goal:
            return path, cost
        if node in visited:
            continue
        visited.add(node)
        for (a, b), (t, d, r) in MAP.items():
            if frozenset((a, b)) in known_blocked:
                continue
            for x, y in ((a, b), (b, a)):
                if x == node and y not in visited:
                    new_cost = cost + wt * t + wr * r + wd * d
                    heapq.heappush(queue, (new_cost, y, path + [y]))
    return None, None


def deliver(title, mode, blocked=()):
    print("\n=== " + title + " (" + mode + ") ===")
    real_blocked = {frozenset(s) for s in blocked}
    known = set()
    location, elapsed = "P", 0
    path, cost = search(location, "W", mode, known)
    print("Initial plan:", " -> ".join(path), "| cost =", round(cost, 1))

    while location != "W":
        nxt = path[1]
        if frozenset((location, nxt)) in real_blocked:
            known.add(frozenset((location, nxt)))
            elapsed += 5
            print("Percept:", location + "-" + nxt, "is blocked")
            path, cost = search(location, "W", mode, known)
            if path is None:
                print("No route left. Robot stops at", location)
                return
            print("New plan:", " -> ".join(path))
            continue
        elapsed += segment(location, nxt)[0]
        print("Move:", location, "->", nxt, "| time =", elapsed, "s")
        location = nxt
        path = path[1:]

    deadline = MODES[mode][3]
    status = "ON TIME" if elapsed <= deadline else "LATE"
    print("Delivered in", elapsed, "s |", status)


deliver("Test 1: Normal operation", "routine")
deliver("Test 2: Unexpected obstacle", "routine", [("A", "C")])
deliver("Test 3: Urgent delivery", "urgent")
deliver("Test 4: All routes blocked", "urgent",
        [("A", "B"), ("A", "C"), ("A", "L")])
