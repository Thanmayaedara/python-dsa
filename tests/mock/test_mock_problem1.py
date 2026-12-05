import pytest

from mock.problem1 import first_one_time_visitor


@pytest.mark.parametrize("log, expected", [
    (["u7", "u3", "u7", "u9", "u3"], "u9"),
    (["a", "b", "c"], "a"),
    (["x", "x"], ""),
    (["solo"], "solo"),
    (["a", "b", "a", "c", "b"], "c"),
    (["a", "b", "b", "c", "a", "d"], "c"),
    (["a", "a", "b", "b", "c", "c"], ""),
    (["id1", "id10", "id1"], "id10"),
])
def test_first_one_time_visitor(log, expected):
    assert first_one_time_visitor(log) == expected


def test_large_log():
    # 100,000 entries: everyone repeats except the very last ID.
    log = [f"u{i}" for i in range(49_999)] * 2 + ["last", "u0"]
    assert first_one_time_visitor(log) == "last"
