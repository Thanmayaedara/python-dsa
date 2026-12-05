import pytest

from stacks.valid_parentheses import is_valid


@pytest.mark.parametrize("s, expected", [
    ("()", True),
    ("()[]{}", True),
    ("(]", False),
    ("([])", True),
    ("{[()()]}", True),
    ("([)]", False),        # closed in the wrong order
    ("(", False),           # never closed
    ("((", False),
    (")", False),           # closer with nothing open
    ("())", False),
    ("]{}", False),
    ("(((())))", True),
])
def test_is_valid(s, expected):
    assert is_valid(s) is expected


def test_long_input():
    assert is_valid("([{" * 3000 + "}])" * 3000) is True
    assert is_valid("(" * 5000 + ")" * 4999) is False
