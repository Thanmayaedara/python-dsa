# Problem 2: Matching Sales Periods

# A store records its net sales for each day. A day can be negative when
# refunds are larger than sales.
#
# Given the list of daily net sales and a target, return how many periods of
# one or more CONSECUTIVE days have a total exactly equal to the target.

# Example 1:
# Input: sales = [1, 1, 1], target = 2
# Output: 2
# Explanation: days 0-1 and days 1-2 each total 2.

# Example 2:
# Input: sales = [1, 2, 3], target = 3
# Output: 2
# Explanation: days 0-1 (1 + 2) and day 2 (3).

# Example 3:
# Input: sales = [3, -3, 3], target = 3
# Output: 3
# Explanation: day 0, day 2, and days 0-2 (3 - 3 + 3).

# Constraints:
# 1 <= len(sales) <= 2 * 10^4
# -1000 <= sales[i] <= 1000
# -10^7 <= target <= 10^7


def count_matching_periods(sales: list[int], target: int) -> int:
    raise NotImplementedError
