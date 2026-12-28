"""ข้อ 36 — 1 = a + 1 + 2 gives a = −2.

y = ax² + x + c through (p, q). ``check`` tries quarters."""
from fractions import Fraction

PARAMS = {'c': 2, 'p': 1, 'q': 1}
ANSWER = -2
VARIANTS = [{'q': 7}, {'c': -5}, {'p': 2, 'q': 12}]


def solve(c=2, p=1, q=1):
    return Fraction(q - p - c, p * p)


def check(c=2, p=1, q=1):
    return next(a for a in (Fraction(i, 4) for i in range(-400, 401)) if a * p * p + p + c == q)
