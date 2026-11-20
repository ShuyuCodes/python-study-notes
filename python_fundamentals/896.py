"""
896. Monotonic Array
Easy
Topics
premium lock icon
Companies
An array is monotonic if it is either monotone increasing or monotone decreasing.

An array nums is monotone increasing if for all i <= j, nums[i] <= nums[j]. An array nums is monotone decreasing if for all i <= j, nums[i] >= nums[j].

Given an integer array nums, return true if the given array is monotonic, or false otherwise.



Example 1:

Input: nums = [1,2,2,3]
Output: true
Example 2:

Input: nums = [6,5,4,4]
Output: true
Example 3:

Input: nums = [1,3,2]
Output: false


Constraints:

1 <= nums.length <= 105
-105 <= nums[i] <= 105
"""


class Solution:
    def isMonotonic(self, nums: list[int]) -> bool:
        # Make sure nums is increasing.
        if nums[-1] < nums[0]:
            nums.reverse()
        for i in range(1, len(nums)):
            if nums[i] < nums[i - 1]:
                return False

        return True

# Solution 2
class Solution:
    def isMonotonic(self, nums: list[int]) -> bool:
        # Make sure nums is increasing.
        if nums[-1] < nums[0]:
            n = list(reversed(nums))  # reversed method return an iterator not a list.
        else:
            n = nums
        for i in range(1, len(n)):
            if n[i] < n[i - 1]:
                return False

        return True

# Solution 3
class Solution:
    def isMonotonic(self, nums: list[int]) -> bool:
        # Make sure nums is increasing.
        if nums[-1] < nums[0]:
            n = nums[::-1] # Use slicing to reverse a list.
        else:
            n = nums
        for i in range(1, len(n)):
            if n[i] < n[i - 1]:
                return False

        return True

# Solution 4
class Solution:
    def isMonotonic(self, nums: list[int]) -> bool:
        increasing = True
        decreasing = True

        for i in range(1,len(nums)):
            if nums[i] < nums[i-1]:
                increasing = False
            elif nums[i] > nums[i-1]:
                decreasing = False

        return increasing or decreasing
