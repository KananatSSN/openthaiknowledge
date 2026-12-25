"""ข้อ 7 — for x ≥ 1: x − 1 ≤ 3 − x, x ≤ 2, so a = 2, in (1.5, 2].

3 is ``c``. ``check`` tests twelfths."""
from fractions import Fraction

PARAMS = {'c': 3}
ANSWER = 2
VARIANTS = [{'c': 5}, {'c': 4}, {'c': 1}]


def solve(c):
    return Fraction(c + 1, 2)


def check(c):
    return max(x for x in (Fraction(k, 12) for k in range(-120, 241)) if abs(x - 1) <= c - x)
