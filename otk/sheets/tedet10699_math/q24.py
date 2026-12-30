"""ข้อ 24 — The common part has the base 8 cm, after moving 12 cm together.

``check`` cuts the common part into strips; s is the 16 cm²."""
from fractions import Fraction
from math import isqrt

PARAMS = {'s': 16}
ANSWER = 3
VARIANTS = [{'s': 36}]


def solve(s=16):
    return Fraction(4 + 2 * isqrt(s), 4)


def check(s=16):
    for half in range(1, 40):                    # time in half seconds
        left, right = Fraction(half), 28 - Fraction(half)
        # heights over x: 12 − (x − left) and 12 − (right − x)
        lo, hi = right - 12, left + 12
        if hi <= lo:
            continue
        peak = (lo + hi) / 2
        area = (hi - lo) * (12 - (peak - left)) / 2
        if area == s:
            return Fraction(half, 2)
    return None

