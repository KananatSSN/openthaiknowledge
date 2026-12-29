"""ข้อ 30 — With L = log₃ x the left side is 2 (L ≠ 2), so L² − 7L + 10 = 0; L = 2 is excluded and x = 3⁵ = 243.

The right side is mL − L² − k. The question asks for the smallest solution, though only one exists here.
``check`` tests every L in steps of 1/4 in the printed equation."""
import math
from fractions import Fraction

PARAMS = {'m': 7, 'k': 8}
ANSWER = 243
VARIANTS = [{'m': 9, 'k': 12}, {'m': 8, 'k': 13}, {'m': 6, 'k': 3}]


def solve(m=7, k=8):
    s = math.isqrt(m * m - 4 * (k + 2))
    roots = [(m - s) // 2, (m + s) // 2]
    return 3 ** min(L for L in roots if L not in (0, 2))


def check(m=7, k=8):
    for i in range(-40, 41):
        L = Fraction(i, 4)                       # x = 3^L; log_x 3 = 1/L
        if L in (0, 2):
            continue
        if (2 * L - 4) / (L - 2) == m * L - (1 / (1 / L)) ** 2 - k:
            return 3 ** int(L) if L.denominator == 1 else 3 ** float(L)
