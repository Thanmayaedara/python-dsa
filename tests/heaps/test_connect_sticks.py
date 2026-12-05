import pytest

from heaps.connect_sticks import connect_sticks


@pytest.mark.parametrize("sticks, expected", [
    ([2, 4, 3], 14),
    ([1, 8, 3, 5], 30),
    ([5], 0),
    ([1, 1], 2),
    ([3, 3, 3, 3], 24),
])
def test_connect_sticks(sticks, expected):
    assert connect_sticks(sticks) == expected
