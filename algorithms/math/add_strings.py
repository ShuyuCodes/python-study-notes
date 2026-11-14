"""
415. Add Strings
Solved
Easy
Topics
premium lock icon
Companies
Given two non-negative integers, num1 and num2 represented as string, return the sum of num1 and num2 as a string.

You must solve the problem without using any built-in library for handling large integers (such as BigInteger). You must also not convert the inputs to integers directly.



Example 1:

Input: num1 = "11", num2 = "123"
Output: "134"
Example 2:

Input: num1 = "456", num2 = "77"
Output: "533"
Example 3:

Input: num1 = "0", num2 = "0"
Output: "0"


Constraints:

1 <= num1.length, num2.length <= 104
num1 and num2 consist of only digits.
num1 and num2 don't have any leading zeros except for the zero itself.
"""

class Solution:
    def addStrings(self, num1: str, num2: str) -> str:

        # Deal with different number of digits.
        # Make sure num2 has longer length than num1.
        if len(num1) != len(num2):

            if len(num1) > len(num2):
                num1, num2 = num2, num1

                # Append '0' to the head of the short string.
        num1 = ''.join(reversed(num1)) + (len(num2) - len(num1)) * '0'
        num1 = ''.join(reversed(num1))

        s = []
        x = 0
        for i, z in zip(reversed(num1), reversed(num2)):
            rev = int(i) + int(z) + x

            # Check if there are only 1 digit in the nums.
            if len(num1) == 1 and len(num2) == 1:
                return str(int(i) + int(z) + x)
            if rev >= 10:
                s.append(str(rev % 10))
                x = 1
            else:
                s.append(str(rev))
                x = 0

        if x == 1:
            s.append(str(x))

        return ''.join(reversed(s))








