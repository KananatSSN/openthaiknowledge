"""ข้อ 9 — 19x − 10 = 180 gives x = 10 and the angles 36°, 60°, 84°, so the ratio is 3 : 7; the options have only 7 : 3.

``check`` tries the values of x; c is the 6 in 3x + 6."""
from fractions import Fraction

PARAMS = {'c': 6}
ANSWER = Fraction(3, 7)
VARIANTS = [{'c': 25}]


def solve(c=6):
    x = Fraction(196 - c, 19)
    angles = (3 * x + c, 7 * x - 10, 9 * x - 6)
    return min(angles) / max(angles)


def check(c=6):
    for k in range(19, 19 * 60):
        x = Fraction(k, 19)
        angles = sorted((3 * x + c, 7 * x - 10, 9 * x - 6))
        if angles[0] > 0 and 2 * sum(angles) == 360:
            return angles[0] / angles[2]

