"""
67. Add Binary
Solved
Medium
Topics
premium lock icon
Companies
Given two binary strings a and b, return their sum as a binary string.



Example 1:

Input: a = "11", b = "1"
Output: "100"
Example 2:

Input: a = "1010", b = "1011"
Output: "10101"


Constraints:

1 <= a.length, b.length <= 104
a and b consist only of '0' or '1' characters.
Each string does not contain leading zeros except for the zero itself.
"""


class Solution:
    def addBinary(self, a: str, b: str) -> str:
        i = len(a) - 1
        j = len(b) - 1
        carry = 0
        result = []

        while i >= 0 or j >= 0 or carry:
            # Step 1: Get the current digits
            digit_a = int(a[i]) if i >= 0 else 0
            digit_b = int(b[j]) if j >= 0 else 0

            # Step 2: Calculate total
            total = digit_a + digit_b + carry

            # Step 3: Calculate bit and carry
            bit = total % 2
            carry = total // 2

            # Step 4: Append bit and move pointers
            result.append(str(bit))

            i -= 1
            j -= 1

        # Step 5: Reverse the result and return
        result.reverse()
        return ''.join(result)
