"""Campus Navigator: shortest walking route between campus buildings (Dijkstra).

Input : map (buildings + walking distance in meters), start, target.
Output: shortest path and its total distance.
"""
import heapq

# (building_a, building_b, distance_in_meters) - paths are two-way
PATHS = [
    ("Gate", "Library", 200),
    ("Gate", "Admin", 350),
    ("Library", "Admin", 120),
    ("Library", "Lab", 300),
    ("Admin", "Cafeteria", 180),
    ("Lab", "Cafeteria", 150),
    ("Lab", "Dorm", 400),
    ("Cafeteria", "Dorm", 220),
    ("Cafeteria", "Gym", 260),
    ("Dorm", "Gym", 100),
]


def build_graph(paths):
    graph = {}
    for a, b, d in paths:
        graph.setdefault(a, []).append((b, d))
        graph.setdefault(b, []).append((a, d))
    return graph


def dijkstra(graph, start, target):
    dist = {node: float("inf") for node in graph}
    prev = {}
    dist[start] = 0
    heap = [(0, start)]

    while heap:
        d, node = heapq.heappop(heap)
        if d > dist[node]:
            continue  # stale heap entry
        if node == target:
            break
        for neighbor, w in graph[node]:
            nd = d + w
            if nd < dist[neighbor]:
                dist[neighbor] = nd
                prev[neighbor] = node
                heapq.heappush(heap, (nd, neighbor))

    if dist[target] == float("inf"):
        return None, float("inf")

    path = [target]
    while path[-1] != start:
        path.append(prev[path[-1]])
    return path[::-1], dist[target]


if __name__ == "__main__":
    graph = build_graph(PATHS)

    for start, target in [("Gate", "Gym"), ("Library", "Dorm"), ("Gate", "Cafeteria")]:
        path, total = dijkstra(graph, start, target)
        print(f"{start} -> {target}")
        print("  route   :", " -> ".join(path))
        print(f"  distance: {total} m\n")

    # sanity check: Gate -> Gym = Gate-Library-Admin-Cafeteria-Gym = 200+120+180+260
    assert dijkstra(graph, "Gate", "Gym")[1] == 760
    print("OK")
