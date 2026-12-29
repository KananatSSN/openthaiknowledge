"""ข้อ 32 — Red and blue are 2/3 of the balls, so there are 36; blue is 1 − 1/3 − 1/4 = 5/12: 15 balls.

``check`` tries the number of balls."""
from fractions import Fraction

PARAMS = {'coloured': 24, 'white': (1, 3), 'red': (1, 4)}
ANSWER = 15
VARIANTS = [{'coloured': 48}, {'red': (1, 6)}, {'white': (1, 5), 'red': (3, 10)}]


def solve(coloured=24, white=(1, 3), red=(1, 4)):
    w, r = Fraction(*white), Fraction(*red)
    return coloured / (1 - w) * (1 - w - r)


def check(coloured=24, white=(1, 3), red=(1, 4)):
    for n in range(coloured, 1000):
        w, r = n * Fraction(*white), n * Fraction(*red)
        if w == n - coloured:
            return n - w - r
