"""ข้อ 37 — with y = x + 2 the roots satisfy y³ − 6y² + 9y − 1 = 0, so Σ1/y = 9/1 and the sum is 27.

The answer is k·Σ1/(xᵢ + shift). ``solve`` shifts the polynomial and uses Vieta; ``check`` finds the roots with numpy."""

from fractions import Fraction

PARAMS = {'poly': (1, 0, -3, 1), 'shift': 2, 'k': 3}
ANSWER = 27
VARIANTS = [{'shift': 1}, {'k': 1}, {'poly': (1, 0, -7, 6)}]


def solve(poly=(1, 0, -3, 1), shift=2, k=3):
    from math import comb
    c = [Fraction(0)] * 4                           # coefficients in y = x + shift, highest first
    for i, a in enumerate(poly):
        deg = 3 - i
        for j in range(deg + 1):                    # (y − shift)^deg
            c[3 - j] += a * comb(deg, j) * (-shift) ** (deg - j)
    v = k * Fraction(c[2], -c[3])
    return int(v) if v.denominator == 1 else float(v)


def check(poly=(1, 0, -3, 1), shift=2, k=3):
    import numpy as np
    r = np.roots(poly)
    v = float(np.real(sum(k / (x + shift) for x in r)))
    return int(round(v)) if abs(v - round(v)) < 1e-7 else v
