"""ข้อ 126 — x is −5, −1 or 3, and only x = −1 leaves a square: [y]² = 4, so [y] = ±2.

``check`` scans x in twelfths and all whole numbers for [y]; s is the sum 5."""
from fractions import Fraction
from math import floor, isqrt

PARAMS = {'s': 5}
ANSWER = (-2, 2)
VARIANTS = [{'s': 10}]


def solve(s=5):
    out = set()
    for x in (-5, -1, 3):
        rest = s - x * x
        if rest >= 0 and isqrt(rest) ** 2 == rest:
            out |= {isqrt(rest), -isqrt(rest)}
    return tuple(sorted(out))


def check(s=5):
    xs = [x for k in range(-240, 241) for x in [Fraction(k, 12)] if abs(x + 3) - abs(x - 1) == x + 1]
    return tuple(y for y in range(-20, 21) if any(floor(x) ** 2 + y * y == s for x in xs))
