"""ข้อ 10 — a = 20, c = 25 and b = 15: x²/400 − y²/225 = 1, so 9x² − 16y² is always 3600.

``f`` and ``d`` are the 25 and 40, in the ratio 5 : 8. ``check`` finds points of the curve by bisection."""
import math
from fractions import Fraction

PARAMS = {'f': 25, 'd': 40}
ANSWER = 3600
TOL = 1e-6
VARIANTS = [{'f': 5, 'd': 8}, {'f': 10, 'd': 16}, {'f': 50, 'd': 80}]


def solve(f, d):
    a2 = Fraction(d * d, 4)
    b2 = f * f - a2
    assert 9 * a2 == 16 * b2                              # otherwise the value changes along the curve
    return 9 * a2


def check(f, d):
    values = []
    for y in (0, f / 3, f, -2 * f):
        lo, hi = 0.0, 50.0 * f
        for _ in range(200):
            x = (lo + hi) / 2
            lo, hi = (x, hi) if math.hypot(x + f, y) - math.hypot(x - f, y) < d else (lo, x)
        values.append(9 * lo * lo - 16 * y * y)
    return values[0] if max(values) - min(values) < 1e-6 else None
