import pytest

from sliding_window.character_replacement import character_replacement


@pytest.mark.parametrize("s, k, expected", [
    ("ABAB", 2, 4),
    ("AABABBA", 1, 4),
    ("AAAA", 0, 4),
    ("ABCDE", 1, 2),
    ("A", 0, 1),
    ("ABBB", 0, 3),
    ("BAAAB", 2, 5),
])
def test_character_replacement(s, k, expected):
    assert character_replacement(s, k) == expected
