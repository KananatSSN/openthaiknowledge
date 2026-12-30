"""ข้อ 1 — 80 ÷ 8.

``check`` tries the speed; t is the time."""
from fractions import Fraction

PARAMS = {'t': 8}
ANSWER = 10
VARIANTS = [{'t': 5}]


def solve(t=8):
    return Fraction(38 + 42, t)


def check(t=8):
    return next(v for v in range(1, 99) if sum(v for _ in range(t)) == 38 + 42)

