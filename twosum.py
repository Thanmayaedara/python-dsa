from typing import list

# 1. Two Sum

# You are given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.

# You may assume that each input would have exactly one solution, and you may not use the same element twice.

# You can return the answer in any order.

 

# Example 1:

# Input: nums = [2,7,11,15], target = 9
# Output: [0,1]
# Explanation: Because nums[0] + nums[1] == 9, we return [0, 1].
# Example 2:

# Input: nums = [3,2,4], target = 6
# Output: [1,2]
# Example 3:

# Input: nums = [3,3], target = 6
# Output: [0,1]
 

# Constraints:

# 2 <= nums.length <= 104
# -109 <= nums[i] <= 109
# -109 <= target <= 109
# Only one valid answer exists.
 

# Follow-up: Can you come up with an algorithm that is less than O(n2) time complexity?

#brute force

def get_target_two_sum_brute_force (nums: list[int], target: int):
    for i in range(len(nums)):
        for j in range(i+1, len(nums)):
            if (nums[i] + nums[j] == target):
                return [i,j]
    raise ValueError('No solution found')

def get_target_two_sum_hash_map (nums: list[int], target: int):
    seen = {}
    for index, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], index]
        seen[num] = index
    raise ValueError('No solution found')

def get_two_sum_indices(nums: list[int], target: int):
    seen = {}
    for index, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], index]
        seen[num] = index
    raise ValueError('No solution found')


def get_two_sum_brute_force(nums: list[int], target: int):
    for i, n1 in enumerate(nums):
        for j, n2 in enumerate(nums[i+1::]):
            if n1+n2 == target:
                return [i,j]

    raise ValueError('no solution found')



if __name__ == "__main__":
    print(get_target_two_sum_brute_force([3, 2, 4], 6))       # [1, 2]
    print(get_target_two_sum_brute_force([3, 3], 6))          # [0, 1]
    print(get_two_sum_brute_force([3, 2, 4], 6))       # [1, 2]
    print(get_two_sum_brute_force([3, 3], 6))          # [0, 1]
    print(get_target_two_sum_hash_map([2, 7, 11, 15], 9))  # [0, 1]
    print(get_target_two_sum_hash_map([3, 2, 4], 6))       # [1, 2]
    print(get_target_two_sum_hash_map([3, 3], 6))          # [0, 1]




