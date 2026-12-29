"""ข้อ 52 — (2x − 1)(3x + 5) = 6x² + 7x − 5; the answer is (p, q, r, s) with (px + q)(rx + s), p ≤ r.

6x² + mx − 5. ``solve`` splits the middle term, ``check`` searches the factors."""
import math
from fractions import Fraction

PARAMS = {'m': 7}
ANSWER = (2, -1, 3, 5)
VARIANTS = [{'m': 13}, {'m': -7}, {'m': 29}]


def solve(m=7):
    d = math.isqrt(m * m + 120)
    factors = []
    for root in (Fraction(-m + d, 12), Fraction(-m - d, 12)):
        factors.append((root.denominator, -root.numerator))
    (p, q), (r, s) = sorted(factors)
    k = 6 // (p * r)
    return (p * k, q * k, r, s)


def check(m=7):
    return next((p, q, r, s) for p in (1, 2) for r in (6 // p,) for q in (-5, -1, 1, 5) for s in (-5 // q,)
                if p * s + q * r == m)
