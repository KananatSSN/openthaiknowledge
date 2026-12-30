"""ข้อ 27 — x = s and y = 2s with s = x² + y² give 5s² = s, s = 1/5, and 1/(x² − y²) = −25/3.

``check`` puts the numbers back in; m is the 2 of the second equation."""
from fractions import Fraction

PARAMS = {'m': 2}
ANSWER = Fraction(-25, 3)
VARIANTS = [{'m': 3}]


def solve(m=2):
    return Fraction((1 + m * m) ** 2, 1 - m * m)


def check(m=2):
    for d in range(1, 60):
        for n in range(1, d + 1):
            x = Fraction(n, d)
            y = m * x
            if x / (x * x + y * y) == 1:
                return 1 / (x * x - y * y)

