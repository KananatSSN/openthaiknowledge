"""ข้อ 18 — every row, column and diagonal sums to 15/15 = 1 (the grid is the Lo Shu square in fifteenths), and
the centre of a 3 × 3 magic square is a third of the line sum: a = 1/3.

The answer is the centre cell. ``solve`` takes the top row's sum over 3; ``check`` closes the middle
row with that sum and confirms both diagonals."""

from fractions import Fraction as F

PARAMS = {'grid': ((F(2, 15), F(7, 15), F(2, 5)), (F(3, 5), None, F(1, 15)), (F(4, 15), F(1, 5), F(8, 15)))}
ANSWER = F(1, 3)
VARIANTS = [{'grid': ((4, 9, 2), (3, None, 7), (8, 1, 6))},
            {'grid': ((-5, 5, 3), (9, None, -7), (-1, -3, 7))},
            {'grid': ((F(3, 4), 2, F(7, 4)), (F(5, 2), None, F(1, 2)), (F(5, 4), 1, F(9, 4)))}]


def solve(grid=PARAMS['grid']):
    return F(sum(grid[0])) / 3


def check(grid=PARAMS['grid']):
    s = F(sum(grid[0]))
    a = s - grid[1][0] - grid[1][2]
    assert grid[0][0] + a + grid[2][2] == s == grid[0][2] + a + grid[2][0]
    return a
