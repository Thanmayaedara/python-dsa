# python-dsa

Data structures and algorithms practice in Python: classic interview problems with tests.

## Problems

Each topic has its own folder, and its tests live in the matching folder under `tests/`.

| Folder | Problems |
|---|---|
| `arrays_hashing/` | `two_sum.py`, `twosum.py`, `group_anagrams.py`, `largest_number.py` |
| `two_pointers/` | `three_sum.py`, `string_compression.py` |
| `sliding_window/` | `length_longest_substring.py`, `character_replacement.py` |
| `strings/` | `repeated_substring_pattern.py` |
| `stacks/` | `valid_parentheses.py`, `daily_temperatures.py` |
| `intervals/` | `merge_intervals.py`, `car_parking.py` |
| `heaps/` | `connect_sticks.py` |
| `graphs/` | `num_of_islands.py`, `rotten_oranges.py`, `djkstras.py`, `connected_components.py` |
| `trees/` | `invert_binary_tree.py`, `same_tree.py`, `subtree.py` |
| `binary_search/` | `median_sorted_arrays.py` |
| `math_problems/` | `palindrome_number.py` |
| `dynamic_programming/` | `k_palindrome.py`, `maximal_square.py` |
| `design/` | `lru_cache.py` |
| `mock/` | `problem1.py`, `problem2.py` (timed mock assessment) |
| `parsing/` | `secret_message.py` |
| `oop/` | `Task.py`, `task_tracker.py`, `madlib.py` |

See [STUDY_PLAN.md](STUDY_PLAN.md) for the order to work through them and tips for timed assessments.

## Run the tests

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest
```

Run one topic with `pytest tests/graphs`, or one file with `pytest tests/stacks/test_valid_parentheses.py`.
