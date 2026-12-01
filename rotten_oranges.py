from collections import deque
# Rotting Oranges

# You are given a grid where each cell is:
#   0 - empty
#   1 - fresh orange
#   2 - rotten orange
# Every minute, any fresh orange directly next to (up, down, left, right) a rotten
# orange becomes rotten. Return the minimum number of minutes until no fresh orange
# is left. If that is impossible, return -1.

# Example 1:
# Input: grid = [[2,1,1],[1,1,0],[0,1,1]]
# Output: 4

# Example 2:
# Input: grid = [[2,1,0,1]]
# Output: -1
# Explanation: The orange at (0,3) can never be reached.

# Example 3:
# Input: grid = [[0,2]]
# Output: 0
# Explanation: There are no fresh oranges, so 0 minutes are needed.

# Constraints:
# 1 <= rows, cols <= 10
# grid[i][j] is 0, 1, or 2

def rotting_oranges(grid: list[list[int]]):
    rows = len(grid)
    cols = len(grid[0])
    num_of_fresh = 0
    rotten = deque()
    minutes = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                num_of_fresh += 1
            if grid[r][c] == 2:
                rotten.append((r,c))

    while rotten and num_of_fresh > 0:
        for _ in range(len(rotten)):
            r, c = rotten.popleft()

            for dr,dc in [(1,0),(-1,0),(0,1),(0,-1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                    grid[nr][nc] = 2
                    num_of_fresh -= 1
                    rotten.append((nr,nc))

        minutes += 1

    return minutes if num_of_fresh == 0 else -1






n = 5,6
tickets = [(1,4),(3,7)]

return [0,1,1,1,1,0]
return [0,0,0,1]

def get_cars(n, tickets):

