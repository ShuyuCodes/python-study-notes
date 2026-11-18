"""
242. Valid Anagram
Solved
Easy
Topics
premium lock icon
Companies
Given two strings s and t, return true if t is an anagram of s, and false otherwise.



Example 1:

Input: s = "anagram", t = "nagaram"

Output: true

Example 2:

Input: s = "rat", t = "car"

Output: false



Constraints:

1 <= s.length, t.length <= 5 * 104
s and t consist of lowercase English letters.


Follow up: What if the inputs contain Unicode characters? How would you adapt your solution to such a case?
"""
# Solution 1
from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if Counter(s) == Counter(t):
            return True
        return False

# Solution 2
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sd = {}
        for x in s:
            if x not in sd:
                sd[x] = 1
            else:
                sd[x] += 1
        td = {}
        for y in t:
            if y not in td:
                td[y] = 1
            else:
                td[y] += 1

        if sd == td:
            return True
        return False
