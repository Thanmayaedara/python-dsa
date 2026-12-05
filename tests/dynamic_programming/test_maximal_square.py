from dynamic_programming.maximal_square import maximal_square


def test_example():
    matrix = [
        ["1", "0", "1", "0", "0"],
        ["1", "0", "1", "1", "1"],
        ["1", "1", "1", "1", "1"],
        ["1", "0", "0", "1", "0"],
    ]
    assert maximal_square(matrix) == 4


def test_diagonal_ones():
    assert maximal_square([["0", "1"], ["1", "0"]]) == 1


def test_all_zero():
    assert maximal_square([["0"]]) == 0


def test_full_grid():
    assert maximal_square([["1"] * 3 for _ in range(3)]) == 9


def test_not_square_grid():
    matrix = [
        ["1", "1", "1", "1"],
        ["1", "1", "1", "1"],
        ["0", "1", "1", "1"],
    ]
    assert maximal_square(matrix) == 9
