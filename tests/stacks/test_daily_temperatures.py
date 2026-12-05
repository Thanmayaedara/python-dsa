import pytest

from stacks.daily_temperatures import daily_temperatures


@pytest.mark.parametrize("temps, expected", [
    ([73, 74, 75, 71, 69, 72, 76, 73], [1, 1, 4, 2, 1, 1, 0, 0]),
    ([30, 40, 50, 60], [1, 1, 1, 0]),
    ([30, 60, 90], [1, 1, 0]),
    ([50], [0]),
    ([90, 80, 70, 60], [0, 0, 0, 0]),       # never gets warmer
    ([50, 50, 50, 60], [3, 2, 1, 0]),       # equal is not warmer
    ([60, 50, 55, 52, 70], [4, 1, 2, 1, 0]),
])
def test_daily_temperatures(temps, expected):
    assert daily_temperatures(temps) == expected


def test_large_input_is_fast_enough():
    # 100,000 days that only get colder, then one hot day at the end.
    # Checking every later day for each day would be about 5 billion steps.
    n = 100_000
    temps = [99 - (i * 68 // n) for i in range(n - 1)] + [100]
    result = daily_temperatures(temps)
    assert result[0] == n - 1
    assert result[-1] == 0
