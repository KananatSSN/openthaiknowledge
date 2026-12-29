"""ข้อ 47 — The coefficients of variation are 2/8 = 0.25, 2/10 = 0.20 and 3/10 = 0.30.

``check`` compares the squares as fractions."""
from fractions import Fraction as F
from math import sqrt

PARAMS = {'means': (8, 10, 10)}
ANSWER = '4'
VARIANTS = [{'means': (10, 10, 10)}, {'means': (12, 10, 10)}]


def _pick(a, b, c):
    t = (a < b and a < c, a == b and a < c, c < a < b, b < a < c, a == b == c)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)


def solve(means=(8, 10, 10)):
    return _pick(*(sqrt(v) / m for v, m in zip((4, 4, 9), means)))


def check(means=(8, 10, 10)):
    return _pick(*(F(v, m * m) for v, m in zip((4, 4, 9), means)))
