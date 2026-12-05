import pytest

from strings.repeated_substring_pattern import repeated_substring_pattern


@pytest.mark.parametrize("s, expected", [
    ("abab", True),
    ("aba", False),
    ("abcabcabcabc", True),
    ("a", False),
    ("aaaa", True),
    ("abac", False),
    ("abaababaab", True),
    ("ababab" + "c", False),
    ("abcabcabc", True),   # repeated 3 times: halves can't catch this
    ("aaa", True),
    ("xyzxyzxyzxyzxyz", True),
])
def test_repeated_substring_pattern(s, expected):
    assert repeated_substring_pattern(s) is expected
