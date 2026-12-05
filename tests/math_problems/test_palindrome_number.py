from math_problems.palindrome_number import (
    is_palindrome_brute_force,
    is_palindrome_convert_to_string,
    is_palindrome_optimize_memory,
)


def test_is_palindrome_brute_force():
    assert is_palindrome_brute_force(-121) == False
    assert is_palindrome_brute_force(121) == True
    assert is_palindrome_brute_force(10) == False
    assert is_palindrome_brute_force(1000) == False
    assert is_palindrome_brute_force(0) == True

def test_is_palindrome_convert_to_string():
    assert is_palindrome_convert_to_string(-121) == False
    assert is_palindrome_convert_to_string(121) == True
    assert is_palindrome_convert_to_string(10) == False
    assert is_palindrome_convert_to_string(1000) == False
    assert is_palindrome_convert_to_string(0) == True

def test_is_palindrome_optimize_memory():
    assert is_palindrome_optimize_memory(-121) == False
    assert is_palindrome_optimize_memory(121) == True
    assert is_palindrome_optimize_memory(10) == False
    assert is_palindrome_optimize_memory(1000) == False
    assert is_palindrome_optimize_memory(0) == True