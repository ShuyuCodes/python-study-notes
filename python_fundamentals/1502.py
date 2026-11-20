"""
1502. Can Make Arithmetic Progression From Sequence
Easy
Topics
premium lock icon
Companies
Hint
A sequence of numbers is called an arithmetic progression if the difference between any two consecutive elements is the same.

Given an array of numbers arr, return true if the array can be rearranged to form an arithmetic progression. Otherwise, return false.



Example 1:

Input: arr = [3,5,1]
Output: true
Explanation: We can reorder the elements as [1,3,5] or [5,3,1] with differences 2 and -2 respectively, between each consecutive elements.
Example 2:

Input: arr = [1,2,4]
Output: false
Explanation: There is no way to reorder the elements to obtain an arithmetic progression.


Constraints:

2 <= arr.length <= 1000
-106 <= arr[i] <= 106
"""


class Solution:
    def canMakeArithmeticProgression(self, arr: list[int]) -> bool:
        arr.sort()
        b = arr[-1]
        s = arr[0]
        n = len(arr)
        if (b - s) % (n - 1) != 0:
            return False
        else:
            d = (b - s) // (n - 1)
            for l in arr:
                if l != s:
                    return False
                else:
                    s += d  # Solution2 does not need to update s, # Memory saved.
        return True

# Solution 2
class Solution:
    def canMakeArithmeticProgression(self, arr: list[int]) -> bool:
        arr.sort()  # Create a copy of original list in Solution 3
        b = arr[-1]
        s = arr[0]
        n = len(arr)
        if (b - s) % (n-1) != 0:
            return False
        else:
            d = (b - s)// (n-1)
            for i, _ in enumerate(arr):
                if arr[i] != arr[0] + i*d:
                    return False
        return True

# Solution 3
class Solution:
    def canMakeArithmeticProgression(self, arr: list[int]) -> bool:
        a = sorted(arr)
        b = a[-1]
        s = a[0]
        n = len(a)
        if (b - s) % (n-1) != 0:
            return False
        else:
            d = (b - s)// (n-1)
            for i, _ in enumerate(a):
                if a[i] != a[0] + i*d:
                    return False
        return True
