# Given two sorted arrays nums1 and nums2 of size m and n respectively, return the median of the two sorted arrays.

# The overall run time complexity should be O(log (m+n)).

 

# Example 1:

# Input: nums1 = [1,3], nums2 = [2]
# Output: 2.00000
# Explanation: merged array = [1,2,3] and median is 2.
# Example 2:

# Input: nums1 = [1,2], nums2 = [3,4]
# Output: 2.50000
# Explanation: merged array = [1,2,3,4] and median is (2 + 3) / 2 = 2.5.
 

# Constraints:

# nums1.length == m
# nums2.length == n
# 0 <= m <= 1000
# 0 <= n <= 1000
# 1 <= m + n <= 2000
# -106 <= nums1[i], nums2[i] <= 106


def get_median_of_two_sorted_arrays(nums1: list[int], nums2: list[int]):
    nums1_marker, nums2_marker = 0
    mid_point = len(nums1)+len(nums2) // 2

    while nums1_marker <= mid_point and nums2_marker <= mid_point:
        num1 = nums1[nums1_marker]
        num2 = nums2[nums2_marker]

        if (num1 < num2):
            nums1_marker += 1

        if (num2 < num1):
            nums2_marker += 1
