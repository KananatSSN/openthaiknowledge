"""ข้อ 23 — with the marks of the class 51–60 spread evenly from 50.5: (30 − f) + f(53 − 50.5)/10 = 27 gives f = 4, the key.

The marks themselves do not fix f. ``n``, ``below`` and ``mark`` are the 30, 27 and 53. ``check`` tries f."""
from fractions import Fraction

PARAMS = {'n': 30, 'below': 27, 'mark': 53}
ANSWER = 4
VARIANTS = [{'mark': Fraction(111, 2)}, {'below': 24}, {'mark': Fraction(109, 2)}]


def solve(n, below, mark):
    return (n - below) / (1 - (Fraction(mark) - Fraction(101, 2)) / 10)


def check(n, below, mark):
    part = (Fraction(mark) - Fraction(101, 2)) / 10
    return next(Fraction(k, 4) for k in range(4 * n + 1) if n - Fraction(k, 4) + Fraction(k, 4) * part == below)
