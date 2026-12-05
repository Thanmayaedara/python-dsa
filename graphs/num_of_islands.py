from collections import deque
# Number of Islands

# Given a 2D grid of "1"s (land) and "0"s (water), return the number of islands.
# An island is a group of land cells connected horizontally or vertically
# (up, down, left, right). Diagonal cells are NOT connected.
# You may assume the grid is surrounded by water on all four edges.

# Example 1:
# Input: grid = [
#   ["1","1","0","0"],
#   ["1","0","0","1"],
#   ["0","0","1","1"],
#   ["0","0","0","0"]
# ]
# Output: 2
# Explanation: Island 1 is (0,0), (0,1), (1,0). Island 2 is (1,3), (2,3), (2,2).

# Example 2:
# Input: grid = [
#   ["1","0","1"],
#   ["0","1","0"],
#   ["1","0","1"]
# ]
# Output: 5
# Explanation: No land cells touch up/down/left/right, so each one is its own island.

# Example 3:
# Input: grid = [
#   ["0","0"],
#   ["0","0"]
# ]
# Output: 0

# Constraints:
# rows == len(grid), cols == len(grid[i])
# 1 <= rows, cols <= 300
# grid[i][j] is "0" or "1"

def num_islands(grid: list[list[str]]) -> int:
    if not grid:
        return 0
    rows = len(grid)
    cols = len(grid[0])
    visited = set()
    count = 0

    def bfs(r:int, c:int):
        queue = deque([(r,c)])
        visited.add((r,c))

        while queue:
            start_row, start_column = queue.popleft()
            for dr,dc in [(1,0),(-1,0),(0,1),(0,-1)]:
                nr,nc = start_row + dr, start_column + dc
                if 0 <= nr < rows and 0 <= nc < cols and (nr,nc) not in visited and grid[nr][nc] == "1":
                    queue.append((nr,nc))
                    visited.add((nr,nc))


    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and (r,c) not in visited:
                bfs(r,c)
                count += 1

    return count