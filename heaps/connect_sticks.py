# Minimum Cost to Connect Sticks

# You have sticks with positive lengths. Joining two sticks of lengths x and y
# costs x + y and gives one stick of length x + y. Keep joining until one stick
# is left. Return the minimum total cost.

# Example 1:
# Input: [2, 4, 3]
# Output: 14     (2+3=5 costs 5, then 5+4=9 costs 9; total 14)

# Example 2:
# Input: [1, 8, 3, 5]
# Output: 30

# Example 3:
# Input: [5]
# Output: 0

# Constraints:
# 1 <= len(sticks) <= 10^4, 1 <= sticks[i] <= 10^4
import heapq

def connect_sticks(sticks: list[int]) -> int:
    heap = list(sticks)
    total = 0
    heapq.heapify(heap)

    while len(heap) > 1:
        first = heapq.heappop(heap)
        second = heapq.heappop(heap)

        joined = first + second

        total += joined
        heapq.heappush(heap, joined)

    return total