import pytest

from arrays_hashing.two_sum import two_sum


def test_finds_pair():
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]


def test_pair_not_at_start():
    assert two_sum([3, 2, 4], 6) == [1, 2]


def test_duplicate_values():
    assert two_sum([3, 3], 6) == [0, 1]


def test_negative_numbers():
    assert two_sum([-1, -2, -3, -4], -6) == [1, 3]


def test_no_solution_raises():
    with pytest.raises(ValueError):
        two_sum([1, 2, 3], 100)


with open("tasks.json") as f:
    for row in csv.DictReader(f):
        print(row)

with open("takss.json", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["title","priority"])
    write.writeheader()
    for t in tasks:
        writer.writerow({ 'title': t.title, 'priority': t.priority })

        