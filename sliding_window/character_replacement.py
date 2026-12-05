# Longest Repeating Character Replacement
# Pattern: sliding window + counts. A window is valid while
#   window_length - count_of_most_common_char <= k

# Given a string s of uppercase letters and an integer k, you may change at most
# k characters to any other uppercase letter. Return the length of the longest
# substring that contains only one repeated letter after those changes.

# Example 1:
# Input: s = "ABAB", k = 2
# Output: 4

# Example 2:
# Input: s = "AABABBA", k = 1
# Output: 4       (change one B in "AABA" to get "AAAA")

# Constraints:
# 1 <= len(s) <= 10^5, 0 <= k <= len(s)


from collections import defaultdict


def character_replacement(s: str, k: int) -> int:
    counts = defaultdict(int)     # letter -> how many in the window
    left = 0
    best = 0

    for right in range(len(s)):
        counts[s[right]] += 1     # grow: add the new letter

        # shrink while it needs more than k changes
        while (right - left + 1) - max(counts.values()) > k:
            counts[s[left]] -= 1  # the letter LEAVING the window
            left += 1

        best = max(best, right - left + 1)

    return best



    
