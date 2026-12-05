# Study plan

How to practise for a timed online coding assessment with the problems in this repo.

## Typical assessment format

- Usually 2 problems (sometimes 3), one easy and one medium, in about 60 to 120 minutes.
- Taken alone, with a timer and proctoring, and no AI tools.
- You write the body of a function you're given; the platform reads the input and calls it.

## Assessment habits

- **Read the given function signature and return type first.** The input-parsing code is already written; don't rewrite the `if __name__ == "__main__":` block.
- **Hidden test cases count, and each one passes or fails on its own.** A brute force that passes 8 of 12 cases beats an unfinished optimal solution. Get something correct submitted, then improve it.
- **Large hidden inputs cause timeouts.** Check the constraints: n = 10^5 means O(n log n) or better. Avoid `x in list` inside loops and `list.pop(0)`.
- **The recursion limit is about 1000.** On big inputs, use BFS or an explicit stack instead of recursive DFS.
- **Run your own edge cases** (empty, one item, all the same) before submitting.
- **Practise without help**, with the timer on.

## Problems by pattern

| Pattern | Problems |
|---|---|
| Arrays / hashing | `arrays_hashing/`: two sum, group anagrams, largest number (custom sort with `functools.cmp_to_key`) |
| Two pointers | `two_pointers/`: three sum, string compression |
| Sliding window | `sliding_window/`: longest substring without repeats, longest repeating character replacement |
| Strings | `strings/`: repeated substring pattern |
| Stacks | `stacks/`: valid parentheses, daily temperatures |
| Intervals | `intervals/`: merge intervals, parking spots |
| Heaps / greedy | `heaps/`: minimum cost to connect sticks |
| Graphs | `graphs/`: number of islands, rotting oranges, Dijkstra, connected components (union-find) |
| Trees | `trees/`: invert, same tree, subtree |
| Binary search | `binary_search/`: median of two sorted arrays |
| Dynamic programming | `dynamic_programming/`: k-palindrome, maximal square |
| Design | `design/`: LRU cache (`OrderedDict`, then dict plus doubly linked list) |
| Mock assessment | `mock/`: two unseen problems for a 75-minute timed run |

## Order to work in

1. Warm up with what you know: merge intervals from memory, then string compression.
2. Strings: repeated substring pattern, largest number.
3. Sliding window and heap: character replacement, connect sticks.
4. New patterns: connected components (union-find), LRU cache.
5. Palindrome: one deletion first, then any k.
6. Timed mock: the two problems in `mock/`, 75 minutes, no notes.
7. Stretch: maximal square.
8. Write from memory again: course schedule, kth largest, implement trie, diameter of a binary tree, balanced binary tree.

## Running the tests

Tests mirror the folders above, for example:

```bash
pytest tests/two_pointers/test_string_compression.py
```

Run one topic with `pytest tests/graphs`, or everything with `pytest`. A new problem's tests fail with `NotImplementedError` until you write the function.
