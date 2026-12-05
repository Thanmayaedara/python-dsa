# Number of Connected Components in an Undirected Graph

# There are n nodes labeled 0..n-1 and a list of undirected edges.
# Return the number of connected components.

# Example 1:
# Input: n = 5, edges = [[0,1],[1,2],[3,4]]
# Output: 2

# Example 2:
# Input: n = 5, edges = [[0,1],[1,2],[2,3],[3,4]]
# Output: 1

# Example 3:
# Input: n = 3, edges = []
# Output: 3

# Constraints:
# 1 <= n <= 2000, edges may repeat
from collections import defaultdict, deque

def count_components(n: int, edges: list[list[int]]) -> int:
    graph = defaultdict(list)

    for a,b in edges:
        graph[a].append(b)
        graph[b].append(a)

    visited = set()
    count = 0

    for start in range(n):
        if start in visited:
            continue
        count += 1
        visited.add(start)
        queue = deque([start])

        while queue:
            node = queue.popleft()

            for neighbor in graph[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

    return count

    

