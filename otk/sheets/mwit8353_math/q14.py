"""ข้อ 14 — shape n is an L of n squares, a column of ⌈(n + 1)/2⌉ over a row, coloured alternately with the corner always white (as in shapes
1-7); shape 77 has its 39 column squares from the top S, W, …, ending white, so 19 shaded there and 19 in the 38 squares of the row: 38
(option 4).

The answer is the number of shaded squares. ``solve`` counts by parity; ``check`` builds the column and row and colours each square
from the corner.
"""

PARAMS = {"n": 77}
ANSWER = 38
VARIANTS = [{"n": 7}, {"n": 6}, {"n": 100}]


def solve(n=77):
    k = (n + 2) // 2                              # column height, ⌈(n + 1)/2⌉
    return k // 2 + (n - k + 1) // 2              # odd distances from the corner: up the column, along the row


def check(n=77):
    k = (n + 2) // 2
    cells = [(r, 0) for r in range(k)] + [(k - 1, c) for c in range(1, n - k + 1)]
    corner = (k - 1, 0)
    return sum(1 for r, c in cells if (abs(r - corner[0]) + abs(c - corner[1])) % 2 == 1)
