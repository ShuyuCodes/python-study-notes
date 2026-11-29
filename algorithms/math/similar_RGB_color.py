
"""
800. Similar RGB Color

The red-green-blue color "#AABBCC" can be written as "#ABC" in shorthand.

For example, "#15c" is shorthand for the color "#1155cc".

The similarity between two colors "#ABCDEF" and "#UVWXYZ" is:

(A-U)^2 + (B-V)^2 + (C-W)^2 +
(D-X)^2 + (E-Y)^2 + (F-Z)^2

where each letter represents an integer in the range 0 to 15.

Given a string color representing a color in hexadecimal format,
return a string representing the color that is most similar
to the given color and in shorthand
(i.e., representing a color with only 3 characters).

Any answer which has the same highest similarity score will be accepted.


Example 1:
    Input: color = "#09f166"
    Output: "#11ee66"

Example 2:
    Input: color = "#4e3fe1"
    Output: "#5544dd"

Example 3:
    Input: color = "#123456"
    Output: "#112244"


Constraints:
    - color.length == 7
    - color[0] == '#'
    - color[i] is either a lowercase English letter ('a' to 'f')
      or a digit ('0' to '9').
    - color is a valid hexadecimal color string.
"""

class Solution:
    def similarRGB(self, color: str) -> str:
        R = int(color[1:3], 16)
        G = int(color[3:5], 16)
        B = int(color[5:7], 16)

        nR = round(R/17) * 17
        nG = round(G/17) * 17
        nB = round(B/17) * 17


        return "#"+format(nR, '02x')+format(nG, '02x')+format(nB, '02x')
