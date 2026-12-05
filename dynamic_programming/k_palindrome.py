# K-Palindrome

# Given a string s and an integer k, return True if s can become a palindrome
# by removing at most k characters.

# Example 1:
# Input: s = "abcdeca", k = 2
# Output: True     (remove "b" and "e")

# Example 2:
# Input: s = "abca", k = 1
# Output: True     (remove "b" or "c")

# Example 3:
# Input: s = "abc", k = 1
# Output: False

# Constraints:
# 1 <= len(s) <= 1000, lowercase English letters, 0 <= k <= len(s)


def is_k_palindrome(s: str, k: int) -> bool:
    n = len(s)
    dp = [[0] * n for _ in range(n)]

    for length in range(2,n+1):
        for i in range(n-length+1):
            j = i+length - 1

            if s[i] == s[j]:
                dp[i][j] = dp[i+1][j-1]
            else:
                dp[i][j] = 1 + min(dp[i+1][j],dp[i][j-1])

    return dp[0][n-1] <= k
