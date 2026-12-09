"""ข้อ 17 — the roots of −4x² − 12x + a are √(144 + 16a)/4 apart: √14 gives a = 5, and the top, at x = −3/2, is 14.

The answer is the maximum. ``check`` bisects a and scans y."""

from fractions import Fraction

PARAMS = {'gap2': 14, 'b': -12, 'c2': -4}
ANSWER = 14
VARIANTS = [{'gap2': 10}, {'gap2': 25}, {'b': -8}]


def solve(gap2=14, b=-12, c2=-4):
    a = Fraction(gap2 * c2 * c2 - b * b, -4 * c2)
    v = a - Fraction(b * b, 4 * c2)
    return int(v) if v.denominator == 1 else float(v)


def check(gap2=14, b=-12, c2=-4):
    import numpy as np
    lo, hi = -1000.0, 1000.0
    for _ in range(200):
        m = (lo + hi) / 2
        r = np.roots([c2, b, m])
        g = abs(r[0] - r[1]) ** 2 if np.all(np.isreal(r)) else -1
        lo, hi = (m, hi) if g < gap2 else (lo, m)
    x = -b / (2 * c2)
    v = c2 * x * x + b * x + lo
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
