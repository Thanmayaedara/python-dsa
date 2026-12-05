# Group Anagrams

# Given a list of words, group the anagrams together. Return a list of groups.
# The groups, and the words inside each group, can be in any order.

# Example 1:
# Input: ["eat", "tea", "tan", "ate", "nat", "bat"]
# Output: [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]

# Example 2:
# Input: [""]
# Output: [[""]]

# Example 3:
# Input: ["a"]
# Output: [["a"]]

# Constraints:
# 1 <= len(words) <= 10^4, 0 <= len(word) <= 100, lowercase English letters
from collections import defaultdict

def group_anagrams(words: list[str]) -> list[list[str]]:
    groups = defaultdict(list)
    for word in words:
        group = "".join(sorted(word))
        groups[group].append(word)

    return list(groups.values())
