"""ข้อ 23 — 9 + 180 + 3 · 221.

``check`` numbers the pages; d is the 852 digits."""
from fractions import Fraction

PARAMS = {'d': 852}
ANSWER = 320
VARIANTS = [{'d': 702}]


def solve(d=852):
    return 99 + Fraction(d - 9 - 180, 3)


def check(d=852):
    n = used = 0
    while used < d:
        n += 1
        used += len(str(n))
    return n if used == d else None

