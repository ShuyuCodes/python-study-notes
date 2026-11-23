"""
507. Perfect Number
Easy
Topics
premium lock icon
Companies
A perfect number is a positive integer that is equal to the sum of its positive divisors, excluding the number itself. A divisor of an integer x is an integer that can divide x evenly.

Given an integer n, return true if n is a perfect number, otherwise return false.



Example 1:

Input: num = 28
Output: true
Explanation: 28 = 1 + 2 + 4 + 7 + 14
1, 2, 4, 7, and 14 are all divisors of 28.
Example 2:

Input: num = 7
Output: false


Constraints:

1 <= num <= 108
"""


class Solution:
    def checkPerfectNumber(self, num: int) -> bool:
        # A perfect number must be greater than 1.
        if num == 1:
            return False

        # 1 is always a proper divisor of num.
        total = 1

        # Check divisors only up to the square root of num.
        # Divisors come in pairs, so checking beyond sqrt(num) is unnecessary.
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                # Add the divisor.
                total += i

                # Find its paired divisor.
                pair = num // i

                # Avoid counting the square root twice for perfect squares.
                if pair != i:
                    total += pair

        # A perfect number equals the sum of all its proper divisors.
        return total == num


