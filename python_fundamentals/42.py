"""
43. Multiply Strings
Solved
Medium
Topics
premium lock icon
Companies
Given two non-negative integers num1 and num2 represented as strings, return the product of num1 and num2, also represented as a string.

Note: You must not use any built-in BigInteger library or convert the inputs to integer directly.



Example 1:

Input: num1 = "2", num2 = "3"
Output: "6"
Example 2:

Input: num1 = "123", num2 = "456"
Output: "56088"


Constraints:

1 <= num1.length, num2.length <= 200
num1 and num2 consist of digits only.
Both num1 and num2 do not contain any leading zero, except the number 0 itself.
"""
class Solution:
    def multiply(self, num1: str, num2: str) -> str:

        # Step 1: Get the lengths of the two input strings
        m = len(num1)
        n = len(num2)

        # Step 2: Create a result list to store each digit
        # The product of an m-digit number and an n-digit number
        # can have at most m + n digits.
        result = [0] * (m + n)

        # Step 3: Multiply digits from right to left
        # Simulate the traditional long multiplication method.
        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):

                # Step 4: Calculate the positions in the result list
                # p + 1: position for the current digit
                # p: position for the carry
                p = i + j

                # Step 5: Multiply the current digits and add
                # the value already stored at the current position.
                total = int(num1[i]) * int(num2[j]) + result[p + 1]

                # Step 6: Handle the digit and carry
                # % 10: keep the current digit (remainder)
                # // 10: calculate the carry (quotient)
                result[p + 1] = total % 10
                result[p] += total // 10

        # Step 7: Convert the integer list into a string
        # map(str, result) converts each integer into a string.
        # ''.join() combines all digits into one string.
        result = ''.join(map(str, result))

        # Step 8: Remove leading zeros
        # lstrip('0') removes zeros from the left.
        # If the result becomes an empty string, return '0' instead.
        return result.lstrip('0') or '0'
