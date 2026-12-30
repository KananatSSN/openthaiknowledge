"""ข้อ 3 — 3A + B = 82 and A + 3B = 54.

``check`` tries the strengths in tenths of a percent; p is the 20.5% in tenths."""
from fractions import Fraction

PARAMS = {'p': 205}
ANSWER = 24
VARIANTS = [{'p': 215}]


def solve(p=205):
    return Fraction(3 * 4 * p - 4 * 135, 8 * 10)


def check(p=205):
    out = [Fraction(a, 10) for a in range(1001) for b in range(1001) if 3 * a + b == 4 * p and a + 3 * b == 4 * 135]
    return out[0] if len(out) == 1 else None

