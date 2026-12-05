# String Compression
# Pattern: two pointers (read pointer + write pointer), "handle the last group".

# Given a list of characters, compress it in place:
# for each group of consecutive repeating characters,
#   - if the group length is 1, write just the character
#   - otherwise write the character followed by the group length
#     (a length of 10 or more is written as separate digit characters).
# Return the new length. Only chars[:new_length] is checked.
# Use O(1) extra space.

# Example 1:
# Input: chars = ["a","a","b","b","c","c","c"]
# Output: 6, chars[:6] = ["a","2","b","2","c","3"]

# Example 2:
# Input: chars = ["a"]
# Output: 1, chars[:1] = ["a"]

# Example 3:
# Input: chars = ["a","b","b","b","b","b","b","b","b","b","b","b","b"]
# Output: 4, chars[:4] = ["a","b","1","2"]

# Constraints:
# 1 <= len(chars) <= 2000


def compress(chars):
    write = 0
    read = 0
    while read < len(chars):
        current_char = chars[read]
        current_char_start = read
        while read < len(chars) and current_char == chars[read]:
            read += 1
        chars[write] = current_char
        write += 1
        group_len = read - current_char_start
        if group_len > 1:
            for c in str(group_len):
                chars[write] = c
                write += 1
    return write




