"""
73. Set Matrix Zeroes
Medium
Topics
premium lock icon
Companies
Hint
Given an m x n integer matrix matrix, if an element is 0, set its entire row and column to 0's.

You must do it in place.



Example 1:


Input: matrix = [[1,1,1],[1,0,1],[1,1,1]]
Output: [[1,0,1],[0,0,0],[1,0,1]]
Example 2:


Input: matrix = [[0,1,2,0],[3,4,5,2],[1,3,1,5]]
Output: [[0,0,0,0],[0,4,5,0],[0,3,1,0]]


Constraints:

m == matrix.length
n == matrix[0].length
1 <= m, n <= 200
-231 <= matrix[i][j] <= 231 - 1


Follow up:

A straightforward solution using O(mn) space is probably a bad idea.
A simple improvement uses O(m + n) space, but still not the best solution.
Could you devise a constant space solution?
"""


class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        rows = set()
        cols = set()

        # First pass: record the original zeros
        for m in range(len(matrix)):
            for n in range(len(matrix[0])):
                if matrix[m][n] == 0:
                    rows.add(m)
                    cols.add(n)

        # Second pass: set the corresponding rows and columns to zero
        for m in range(len(matrix)):
            for n in range(len(matrix[0])):
                if m in rows or n in cols:
                    matrix[m][n] = 0


# Solution 2

class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        m = len(matrix)
        n = len(matrix[0])

        # Check whether first row and first column contain any zero
        first_row_flag = any(matrix[0][j] == 0 for j in range(n))
        first_column_flag = any(matrix[i][0] == 0 for i in range(m))

        # Mark zero on first row and column
        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0
                    matrix[0][j] = 0

        # Set columns and rows to zeroes
        # Hint: If matrix[i][0] == 0 OR matrix[0][j] == 0,
        # set matrix[i][j] to 0.
        for i in range(1, m):
            for j in range(1, n):
                if matrix[0][j] == 0 or matrix[i][0] == 0:
                    matrix[i][j] = 0

        # Set first row and column to zeroes if there is any zero and flag is True
        if first_row_flag:
            for j in range(n):
                matrix[0][j] = 0
        if first_column_flag:
            for i in range(m):
                matrix[i][0] = 0
