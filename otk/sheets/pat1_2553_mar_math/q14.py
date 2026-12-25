"""ข้อ 14 — a⃗·b⃗ = 1 − 2p − 3p² = 0 gives p = ⅓ or −1, and |b⃗|² = 5p² + 4 = 9 leaves p = −1, in (−3/2, 0).

The ½ of a⃗ is ``m`` and |b⃗|² is ``size2``. ``check`` tries p in steps of 1/12."""
from fractions import Fraction
from math import isqrt

PARAMS = {'m': Fraction(1, 2), 'size2': 9}
ANSWER = -1
VARIANTS = [{'m': Fraction(5, 2)}, {'m': 8, 'size2': 24}, {'m': 4, 'size2': 24}]


def solve(m, size2):
    root = isqrt((size2 - 4) // 5)
    return next(p for p in (root, -root) if 2 * m - 2 * p - 3 * p * p == 0)


def check(m, size2):
    out = []
    for k in range(-60, 61):
        p = Fraction(k, 12)
        a, b = (1, m, -3 * p), (-2 * p, 2, p)
        if sum(u * v for u, v in zip(a, b)) == 0 and sum(v * v for v in b) == size2:
            out.append(p)
    return out[0] if len(out) == 1 else None
