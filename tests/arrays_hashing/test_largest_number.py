import pytest

from arrays_hashing.largest_number import largest_number


@pytest.mark.parametrize("nums, expected", [
    ([10, 2], "210"),
    ([3, 30, 34, 5, 9], "9534330"),
    ([0, 0], "0"),
    ([1], "1"),
    ([432, 43243], "43243432"),
    ([0, 9, 0], "900"),
    ([121, 12], "12121"),
])
def test_largest_number(nums, expected):
    assert largest_number(nums) == expected
