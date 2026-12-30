"""ข้อ 26 — A third of 420.

``check`` tries the number; a is the number of shop A."""
from fractions import Fraction

PARAMS = {'a': 140}
ANSWER = 140
VARIANTS = [{'a': 160}]


def solve(a=140):
    return (a + Fraction(a, 2) + 210) / 3


def check(a=140):
    return next(d for d in range(10, 9999, 10) if 4 * d == a + a // 2 + 210 + d)

