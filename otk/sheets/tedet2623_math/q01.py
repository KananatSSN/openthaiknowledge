"""ข้อ 1 — 37.5 − 32.5.

``check`` works in grams; t is the 37,500 g."""
from fractions import Fraction

PARAMS = {'t': 37500}
ANSWER = 5
VARIANTS = [{'t': 36500}]


def solve(t=37500):
    return Fraction(t - 32500, 1000)


def check(t=37500):
    return next(k for k in range(50) if 32500 + 1000 * k == t)

