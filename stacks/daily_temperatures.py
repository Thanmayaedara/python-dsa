# Daily Temperatures

# Given a list of daily temperatures, return a list answer where answer[i] is
# the number of days you have to wait after day i to get a warmer temperature.
# If there is no future day that is warmer, answer[i] is 0.

# Example 1:
# Input: temperatures = [73, 74, 75, 71, 69, 72, 76, 73]
# Output: [1, 1, 4, 2, 1, 1, 0, 0]

# Example 2:
# Input: temperatures = [30, 40, 50, 60]
# Output: [1, 1, 1, 0]

# Example 3:
# Input: temperatures = [30, 60, 90]
# Output: [1, 1, 0]

# Constraints:
# 1 <= len(temperatures) <= 10^5
# 30 <= temperatures[i] <= 100


def daily_temperatures(temperatures: list[int]) -> list[int]:
    result = [0] * len(temperatures)
    stack = []

    for i, temp in enumerate(temperatures):
        while stack and temp > temperatures[stack[-1]]:
            index = stack.pop()
            result[index] = i - index
        stack.append(i)

    return result

