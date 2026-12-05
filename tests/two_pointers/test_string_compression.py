from two_pointers.string_compression import compress


def check(chars, expected):
    n = compress(chars)
    assert n == len(expected)
    assert chars[:n] == expected


def test_example():
    check(["a", "a", "b", "b", "c", "c", "c"], ["a", "2", "b", "2", "c", "3"])


def test_single_char():
    check(["a"], ["a"])


def test_two_digit_count():
    check(["a"] + ["b"] * 12, ["a", "b", "1", "2"])


def test_same_char_in_separate_groups():
    check(["a", "a", "a", "b", "b", "a", "a"], ["a", "3", "b", "2", "a", "2"])


def test_last_group_is_written():
    check(["a", "b", "c"], ["a", "b", "c"])


def test_hundred():
    check(["z"] * 100, ["z", "1", "0", "0"])
