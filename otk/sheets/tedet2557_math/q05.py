"""ข้อ 5 — 450 − 6 per rainy day = 390.

``check`` tries the 31 counts; t is the 390 trees."""
from fractions import Fraction

PARAMS = {'t': 390}
ANSWER = 10
VARIANTS = [{'t': 360}]


def solve(t=390):
    return Fraction(30 * 15 - t, 6)


def check(t=390):
    out = [r for r in range(31) if 9 * r + 15 * (30 - r) == t]
    return out[0] if out else None

