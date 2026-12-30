"""ข้อ 7 — 4 pupils for a box.

``check`` tries the size of a box; t is the total."""
from fractions import Fraction

PARAMS = {'t': 72}
ANSWER = 12
VARIANTS = [{'t': 90}]


def solve(t=72):
    return Fraction(t, 4 + 5 + 2 + 7) * (5 - 2)


def check(t=72):
    one = next(n for n in range(1, 99) if 4 * n + 5 * n + 2 * n + 7 * n == t)
    return len(range(2 * one, 5 * one))

