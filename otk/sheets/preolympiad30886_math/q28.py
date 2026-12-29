"""ข้อ 28 — x − 3 = 16, so x = 19.

p(x − q)/4 = r. ``check`` tries quarters."""
from fractions import Fraction

PARAMS = {'p': 5, 'q': 3, 'r': 20}
ANSWER = 19
VARIANTS = [{'r': 10}, {'q': -2}, {'p': 8, 'r': 6}]


def solve(p=5, q=3, r=20):
    return Fraction(4 * r, p) + q


def check(p=5, q=3, r=20):
    return next(x for x in (Fraction(i, 4) for i in range(-400, 401)) if p * (x - q) / 4 == r)
