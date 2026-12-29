"""ข้อ 14 — the middle −1/3 is −b/a and the half width 3 is 9/a, so a = 3, b = 1.

``check`` solves a·x + b = ±9 at the two ends."""
from fractions import Fraction

PARAMS = {'lo': (-10, 3), 'hi': (8, 3), 'c': 9}
ANSWER = 4
VARIANTS = [{'lo': (-5, 1), 'hi': (1, 1)}, {'c': 18}]


def solve(lo=(-10, 3), hi=(8, 3), c=9):
    p, q = Fraction(*lo), Fraction(*hi)
    a = 2 * c / (q - p)
    return a - a * (p + q) / 2


def check(lo=(-10, 3), hi=(8, 3), c=9):
    p, q = Fraction(*lo), Fraction(*hi)
    # ap + b = −c and aq + b = c, by Cramer's rule
    det = p - q
    a, b = (-c - c) / det, (p * c + q * c) / det
    assert abs(a * p + b) == c == abs(a * q + b) and a > 0
    return a + b
