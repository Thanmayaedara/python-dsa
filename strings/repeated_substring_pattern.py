# Repeated Substring Pattern
# Pattern: strings. Try every length that divides len(s); there is also a
# one-line trick (think about s + s).

# Given a string s, return True if s can be built by taking a substring of it
# and repeating that substring two or more times.

# Example 1:
# Input: s = "abab"
# Output: True   ("ab" twice)

# Example 2:
# Input: s = "aba"
# Output: False

# Example 3:
# Input: s = "abcabcabcabc"
# Output: True   ("abc" four times, or "abcabc" twice)

# Constraints:
# 1 <= len(s) <= 10^4, lowercase English letters


def repeated_substring_pattern(s: str) -> bool:
    slength = len(s)
    l = 1

    while l <= slength // 2:
        if slength % l == 0:
            build_string = s[:l] * (slength // l)
            if build_string == s:
                return True
        l += 1

    return False
