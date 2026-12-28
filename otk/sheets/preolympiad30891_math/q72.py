"""ข้อ 72 — 6 + 3k = 5 gives k = −1/3.

(h, k) lies on px + qy = c. ``check`` uses the slope from the x-intercept."""
from fractions import Fraction

PARAMS = {'h': 3, 'p': 2, 'q': 3, 'c': 5}
ANSWER = Fraction(-1, 3)
VARIANTS = [{'h': 1}, {'c': 12}, {'h': -2, 'p': 5, 'q': 4}]


def solve(h=3, p=2, q=3, c=5):
    return Fraction(c - p * h, q)


def check(h=3, p=2, q=3, c=5):
    return Fraction(-p, q) * (h - Fraction(c, p))
