def two_sum(nums, target):
    """
    Solves the two sum problem.
    Given an array of integers 'nums' and an integer 'target', 
    return indices of the two numbers such that they add up to 'target'.

    Args:
        nums (List[int]): List of integers.
        target (int): Target sum.

    Returns:
        List[int]: Indices of the two numbers adding up to target.

    Raises:
        ValueError: If no solution is found.
    """
    lookup = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in lookup:
            return [lookup[complement], i]
        lookup[num] = i
    raise ValueError("No two sum solution found")



def two_sum_duplicate(nums, target):
    lookup = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in lookup:
            return [lookup[complement], i]
        lookup[num] = i
    raise ValueError('no solution found')


def two_sum_latest(nums, target):
    seen = {}
    for i,n in enumerate(nums):
        complement = target - n
        if complement in seen:
            return [i, seen[complement]]
        seen[n] = i
    raise ValueError("no solution found")







