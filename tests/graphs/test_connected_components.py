import pytest

from graphs.connected_components import count_components


@pytest.mark.parametrize("n, edges, expected", [
    (5, [[0, 1], [1, 2], [3, 4]], 2),
    (5, [[0, 1], [1, 2], [2, 3], [3, 4]], 1),
    (3, [], 3),
    (4, [[0, 1], [1, 0], [2, 3]], 2),
    (4, [[0, 1], [1, 2], [2, 0]], 2),
    (1, [], 1),
])
def test_count_components(n, edges, expected):
    assert count_components(n, edges) == expected


def test_long_chain():
    # A 2000-node chain: recursive DFS can hit Python's recursion limit.
    n = 2000
    edges = [[i, i + 1] for i in range(n - 1)]
    assert count_components(n, edges) == 1
