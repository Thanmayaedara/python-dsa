# Problem 1: First One-Time Visitor

# A website records the ID of every visitor in the order they arrive. The same
# visitor can appear many times.
#
# Return the ID of the first visitor (in arrival order) who appears in the log
# exactly once. If every visitor appears more than once, return "".

# Example 1:
# Input: log = ["u7", "u3", "u7", "u9", "u3"]
# Output: "u9"
# Explanation: "u7" and "u3" appear twice. "u9" appears once.

# Example 2:
# Input: log = ["a", "b", "c"]
# Output: "a"

# Example 3:
# Input: log = ["x", "x"]
# Output: ""

# Constraints:
# 1 <= len(log) <= 10^5
# Each ID is a non-empty string of letters and digits, at most 20 characters.


def first_one_time_visitor(log: list[str]) -> str:
    raise NotImplementedError
