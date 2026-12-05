# Largest Number
# Pattern: sorting with a custom comparison. New Python tool:
#   from functools import cmp_to_key
#   sorted(items, key=cmp_to_key(compare))   # compare(a, b) returns -1, 0 or 1

# Given a list of non-negative integers, arrange them so they form the largest
# number. Return it as a string (it can be too big for an int).

# Example 1:
# Input: nums = [10, 2]
# Output: "210"

# Example 2:
# Input: nums = [3, 30, 34, 5, 9]
# Output: "9534330"

# Example 3:
# Input: nums = [0, 0]
# Output: "0"      (not "00")

# Constraints:
# 1 <= len(nums) <= 100, 0 <= nums[i] <= 10^9
from functools import cmp_to_key


def largest_number(nums: list[int]) -> str:
    def compare(a: str, b: str) -> int:
        if a + b > b + a:
            return -1
        if a + b < b + a:
            return 1
        return 0

    strs = [str(n) for n in nums]

    strs.sort(key=cmp_to_key(compare))
    result = "".join(strs)

    if result[0] == "0":
        return "0"

    return result