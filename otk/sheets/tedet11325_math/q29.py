"""ข้อ 29 — 15 − 2x = 7, and −x + 4 is then 0; the other case gives x = 11, where −7 is smaller than 7.

``check`` tries x in quarters; n is the 15."""
from fractions import Fraction

PARAMS = {'n': 15}
ANSWER = 4
VARIANTS = [{'n': 1}]


def solve(n=15):
    x = Fraction(n - 7, 2)
    if 4 - x <= 7:
        return x
    x = Fraction(n - 4)
    return x if 4 - x >= 7 else None


def check(n=15):
    out = [Fraction(k, 4) for k in range(-200, 201) if max(4 * 4 - k, 4 * 7) == 4 * n - 2 * k]
    return out[0] if len(out) == 1 else None

