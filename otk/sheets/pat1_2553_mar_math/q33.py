"""ข้อ 33 — w⃗ = t(−4, 3, 2) and u⃗·w⃗ = 8t = 2, so w⃗ = (−1, ¾, ½), which also fits 2 + a = 1. a + 4b + 2c = 3.

``m`` are the weights 1, 4, 2. ``check`` solves the conditions on a, b, c without t."""
from fractions import Fraction

PARAMS = {'m': (1, 4, 2)}
ANSWER = 3
VARIANTS = [{'m': (1, 1, 1)}, {'m': (0, 8, -2)}, {'m': (-3, 0, 6)}]


def solve(m):
    t = Fraction(1, 4)
    return sum(k * t * v for k, v in zip(m, (-4, 3, 2)))


def check(m):
    a = 1 - 2                                             # from v + w
    # 2b + 3c = 2 − a, and w × (−4, 3, 2) = 0
    out = [m[0] * a + m[1] * b + m[2] * c for k in range(-48, 49) for b in (Fraction(k, 12),) for c in ((2 - a - 2 * b) / 3,)
           if 2 * b == 3 * c and 3 * a == -4 * b and 2 * a == -4 * c]
    return out[0] if len(out) == 1 else None
