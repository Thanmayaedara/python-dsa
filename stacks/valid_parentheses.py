# Valid Parentheses

# Given a string s containing only the characters "(", ")", "{", "}", "[" and "]",
# return True if the string is valid.
# A string is valid if:
#   1. Every open bracket is closed by the same type of bracket.
#   2. Open brackets are closed in the correct order.
#   3. Every close bracket has a matching open bracket of the same type.

# Example 1:
# Input: s = "()"
# Output: True

# Example 2:
# Input: s = "()[]{}"
# Output: True

# Example 3:
# Input: s = "(]"
# Output: False

# Example 4:
# Input: s = "([])"
# Output: True

# Constraints:
# 1 <= len(s) <= 10^4
# s consists only of the characters "()[]{}"


def is_valid(s: str) -> bool:
    pairs = {")":"(","]":"[","}":"{"}
    stack = []
    for c in s:
        if c in pairs:
            if not stack or stack[-1] != pairs[c]:
                return False
            stack.pop()
        else:
            stack.append(c)

    return not stack
