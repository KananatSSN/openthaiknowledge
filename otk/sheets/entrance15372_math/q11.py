"""ข้อ 11 — a = ±2, and b may be anything but −5: 2 · 10.

``check`` evaluates f(1) for every pair."""
from fractions import Fraction as F

PARAMS = {'m': 5}
ANSWER = 20
VARIANTS = [{'m': 4}, {'m': 7}]


def solve(m=5):
    return 2 * (2 * m + 1 - (m >= 5))


def check(m=5):
    S = range(-m, m + 1)
    return sum(1 for a in S for b in S if 1 + b + 4 and F(1 - 1 - 4 + a * a, 1 + b + 4) == 0)
