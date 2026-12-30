"""ข้อ 20 — 5n − 15 < 3n + 9, so n is 4 to 11.

``check`` tries the numbers; t is the 0.6 in tenths."""
from fractions import Fraction

PARAMS = {'t': 6}
ANSWER = 8
VARIANTS = [{'t': 5}]


def solve(t=6):
    last = -(-(30 + 3 * t) // (10 - t)) - 1
    return last - 3


def check(t=6):
    return sum(Fraction(n - 3, n + 3) < Fraction(t, 10) for n in range(4, 1000))

