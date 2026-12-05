# Given an integer x, return true if x is a palindrome, and false otherwise.

# Example 1:

# Input: x = 121
# Output: true
# Explanation: 121 reads as 121 from left to right and from right to left.
# Example 2:

# Input: x = -121
# Output: false
# Explanation: From left to right, it reads -121. From right to left, it becomes 121-. Therefore it is not a palindrome.
# Example 3:

# Input: x = 10
# Output: false
# Explanation: Reads 01 from right to left. Therefore it is not a palindrome.

# Constraints:

# -231 <= x <= 231 - 1
 
# Follow up: Could you solve it without converting the integer to a string?


# O(log n) for both space and time complexity where n stands for the value of integer x
# O(d) memory where d is number of digits and time complexity is O(log n)

def is_palindrome_brute_force(x: int):
    if x < 0:
        return False

    digits = []
    while x > 0:
        digits.append(x % 10)
        x //= 10

    print('digits', digits)
    n = len(digits)
    for i in range(n // 2):
        if digits[i] != digits[n-1-i]:
            return False

    return True


def is_palindrome_convert_to_string(x: int):
    s = str(x)
    return s == s[::-1]



def is_palindrome_optimize_memory(x: int):
    if (x < 0) or (x % 10 == 0 and x != 0):
        return False
    
    half_reversed = 0
    while x > half_reversed:
        half_reversed = half_reversed * 10 + x % 10
        x //= 10

    return x == half_reversed or x == half_reversed // 10


if __name__ == "__main__":
    print(is_palindrome_brute_force(-121)) #false
    print(is_palindrome_brute_force(10)) #false
    print(is_palindrome_brute_force(121)) #true
    print(is_palindrome_convert_to_string(-121)) #false
    print(is_palindrome_convert_to_string(10)) #false
    print(is_palindrome_convert_to_string(121)) #true
    print(is_palindrome_optimize_memory(-121)) #false
    print(is_palindrome_optimize_memory(10)) #false
    print(is_palindrome_optimize_memory(121)) #true


def is_palindrome(x):
    if ( x < 0 ) or (x % 10 == 0 and x != 0):
        return False

    half_reversed = 0
    while x > half_reversed:
        half_reversed = half_reversed * 10 + x % 10
        x //= 10

    return x == half_reversed or x == half_reversed // 10

