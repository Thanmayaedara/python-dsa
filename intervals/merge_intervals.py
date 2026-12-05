# Merge Intervals
# Pattern: intervals. Sort by start, then extend or start a new interval.
# You studied this before: it's on the study sheet. Write it from memory.

# Given a list of intervals [start, end], merge all overlapping intervals and
# return them sorted by start. Intervals that touch ([1,4] and [4,5]) overlap.

# Example 1:
# Input: [[1,3],[2,6],[8,10],[15,18]]
# Output: [[1,6],[8,10],[15,18]]

# Example 2:
# Input: [[1,4],[4,5]]
# Output: [[1,5]]

# Example 3:
# Input: [[4,7],[1,4]]       (not sorted)
# Output: [[1,7]]

# Constraints:
# 0 <= len(intervals) <= 10^4, start <= end


def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:
    sorted_intervals = sorted(intervals)
    merged_intervals = []
    for start, stop in sorted_intervals:
        if merged_intervals and start <= merged_intervals[-1][1]:
            merged_intervals[-1][1] = max(merged_intervals[-1][1], stop)
        else:
            merged_intervals.append([start, stop])

    return merged_intervals