import pytest

from mock.problem2 import count_matching_periods


@pytest.mark.parametrize("sales, target, expected", [
    ([1, 1, 1], 2, 2),
    ([1, 2, 3], 3, 2),
    ([3, -3, 3], 3, 3),
    ([5], 5, 1),
    ([5], 3, 0),
    ([0, 0, 0], 0, 6),
    ([1, -1, 1, -1], 0, 4),
    ([-2, -3, 4, 1], -1, 1),
    ([2, 4, 6], 100, 0),
])
def test_count_matching_periods(sales, target, expected):
    assert count_matching_periods(sales, target) == expected


def test_large_input_is_fast_enough():
    # 20,000 days. Checking every start/end pair is about 200 million sums,
    # which takes far too long in Python. This should finish in well under a second.
    sales = [1, -1] * 10_000
    assert count_matching_periods(sales, 0) == 100_000_000
