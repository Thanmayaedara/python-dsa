import heapq


def dijkstra(graph, start):
    distances = {node: float('inf') for node in graph}
    distances[start] = 0

    pq = [(0, start)]

    while pq:
        current_distance, current_node = heapq.heappop(pq)

        # Ignore outdated entry
        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node]:
            new_distance = current_distance + weight

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                heapq.heappush(pq, (new_distance, neighbor))

    return distances


graph = {
    "A": [("B", 4), ("C", 2)],
    "B": [("A", 4), ("D", 1)],
    "C": [("A", 2), ("D", 3)],
    "D": [("B", 1), ("C", 3)]
}

print(dijkstra(graph, "A"))