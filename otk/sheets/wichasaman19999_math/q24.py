"""ข้อ 24 — the median class 50–59 holds 48 − 40 = 8 students; with lower boundary 49.5, Med = 49.5 + (24 − 20)/8 · 10 = 54.5.

The answer is the grouped median. ``solve`` interpolates up from the lower boundary; ``check`` interpolates down
from the upper boundary, counting the students above the class."""

from fractions import Fraction

PARAMS = {'n': 48, 'below': 20, 'above': 20, 'lower': 50, 'width': 10}
ANSWER = Fraction(109, 2)
VARIANTS = [{'below': 16, 'above': 22}, {'n': 60, 'below': 25, 'above': 15}, {'lower': 30, 'width': 5}]


def solve(n=48, below=20, above=20, lower=50, width=10):
    f = n - below - above
    return lower - Fraction(1, 2) + (Fraction(n, 2) - below) / f * width


def check(n=48, below=20, above=20, lower=50, width=10):
    f = n - below - above
    U = lower + width - Fraction(1, 2)
    return U - (Fraction(n, 2) - above) / f * width
