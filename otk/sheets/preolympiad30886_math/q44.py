"""ข้อ 44 — (a + 2)(2a − 5) = 0, so a = −2 or 5/2.

2a(a + p) = q(a + p), as 5a + 10 = 5(a + 2). ``check`` scans halves."""
from fractions import Fraction

PARAMS = {'p': 2, 'q': 5}
ANSWER = (-2, Fraction(5, 2))
VARIANTS = [{'p': 4}, {'q': 9}, {'p': 7, 'q': -3}]


def solve(p=2, q=5):
    return tuple(sorted((Fraction(-p), Fraction(q, 2))))


def check(p=2, q=5):
    return tuple(a for a in (Fraction(i, 2) for i in range(-100, 101)) if 2 * a * (a + p) == q * a + q * p)
