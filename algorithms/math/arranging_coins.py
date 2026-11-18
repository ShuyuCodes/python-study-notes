# class Solution:
#     def arrangeCoins(self, n: int) -> int:
#
#
# class Solution:
#     def arrangeCoins(self, n: int) -> int:
#

def arrangeCoins(n: int) -> int:

    x = 1
    while n - x >= 0:
        print(x, 'x')
        n -= x
        print(n, 'n')
        x += 1
        print(x, '2x', '\n')

    if n == x:
         return x
    if n < x:
        return x -1




print(arrangeCoins(2))
