"""
504. Base 7
Easy
Topics
premium lock icon
Companies
Given an integer num, return a string of its base 7 representation.



Example 1:

Input: num = 100
Output: "202"
Example 2:

Input: num = -7
Output: "-10"


Constraints:

-107 <= num <= 107
"""


class Solution:
    def convertToBase7(self, num: int) -> str:

        if num == 0:
            return "0"

        is_negative = num < 0
        num = abs(num)

        result = []

        while num > 0:
            remainder = num % 7
            result.append(str(remainder))
            num //= 7

        answer = ''.join(result[::-1])

        if is_negative:
            answer = '-' + answer

        return answer


num = -7
print(Solution().convertToBase7(num))
