import pytest

from dynamic_programming.k_palindrome import is_k_palindrome


@pytest.mark.parametrize("s, k, expected", [
    ("racecar", 0, True),
    ("ab", 0, False),
    ("abca", 1, True),
    ("abc", 1, False),
    ("abc", 2, True),
    ("abcdeca", 2, True),
    ("abcdeca", 1, False),
    ("abbababa", 1, True),
    ("a", 0, True),
])
def test_is_k_palindrome(s, k, expected):
    assert is_k_palindrome(s, k) is expected


def test_long_input_is_fast_enough():
    # 1000 chars and a large k: branching on every mismatch would time out.
    s = "ab" * 500
    assert is_k_palindrome(s, 1) is True
    assert is_k_palindrome("abcdefghij" * 100, 900) is True
    assert is_k_palindrome("abcdefghij" * 100, 800) is False
