"""
509. Fibonacci Number
Solved
Easy
Topics
premium lock icon
Companies
The Fibonacci numbers, commonly denoted F(n) form a sequence, called the Fibonacci sequence, such that each number is the sum of the two preceding ones, starting from 0 and 1. That is,

F(0) = 0, F(1) = 1
F(n) = F(n - 1) + F(n - 2), for n > 1.
Given n, calculate F(n).



Example 1:

Input: n = 2
Output: 1
Explanation: F(2) = F(1) + F(0) = 1 + 0 = 1.
Example 2:

Input: n = 3
Output: 2
Explanation: F(3) = F(2) + F(1) = 1 + 1 = 2.
Example 3:

Input: n = 4
Output: 3
Explanation: F(4) = F(3) + F(2) = 2 + 1 = 3.


Constraints:

0 <= n <= 30
"""
# Solution 1 Dictionary & Iteration
# Runtime better
class Solution:
    def fib(self, n: int) -> int:
        f = {}
        f[0] = 0
        f[1] = 1

        for i in range(2, n + 1):
            f[i] = f[i-1] + f[i-2]

        return f[n]

# Solution 2 Recursion
# Memory Better
class Solution:
    def fib(self, n: int) -> int:
        if n == 0:
            return 0
        if n == 1:
            return 1

        return self.fib(n - 1) + self.fib(n - 2)


# Solution 3 Two variables & Iteration
# Runtime better
class Solution:
    def fib(self, n: int) -> int:

        if n <= 1:
            return n
        a = 0
        b = 1
        for i in range(2, n + 1):
            a, b = b, a + b

        return b

# Solution 4 Recursion & Memoization
class Solution:
    def fib(self, n: int) -> int:
        memo = {}

        def helper(n):
            if n <= 1:
                return n
            if n not in memo:
                memo[n] = helper(n - 1) + helper(n - 2)
            return memo[n]

        return helper(n)


