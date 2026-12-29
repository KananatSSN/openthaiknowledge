"""ข้อ 63 — The lines are 3x − 8y = 4 through (4, 1) and x + 2y = 6 through (0, 3) and (6, 0): graph ก.

The answer is the crossing point, which with the intercept (0, 3) picks the graph. The second line is
0.5x + y = c. ``check`` scans the line."""
from fractions import Fraction

PARAMS = {'c': 3}
ANSWER = (4, 1)
VARIANTS = [{'c': 10}, {'c': -4}, {'c': 17}]


def solve(c=3):
    # y = c − x/2 in 3x − 8y = 4
    x = Fraction(4 + 8 * c, 7)
    return (x, c - x / 2)


def check(c=3):
    return next((x, c - x / 2) for x in (Fraction(i, 7) for i in range(-700, 701))
                if x / 4 - Fraction(2, 3) * (c - x / 2) == Fraction(1, 3))
