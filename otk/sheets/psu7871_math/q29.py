"""ข้อ 29 — focus (0, −3) and directrix y = −5 give x² = 4(y + 4); it crosses the x-axis at ±4 and encloses
∫₋₄⁴ (4 − x²/4) dx = 64/3.

The answer is the area. ``check`` finds the curve point by point from the equal distances and integrates numerically."""

from fractions import Fraction

PARAMS = {'focus': -3, 'directrix': -5}
ANSWER = 64 / 3
VARIANTS = [{'directrix': -7}, {'focus': -1}, {'focus': -2, 'directrix': -6}]
TOL = 1e-4


def solve(focus=-3, directrix=-5):
    v = Fraction(focus + directrix, 2)
    p = Fraction(focus - directrix, 2)
    import math
    w = math.sqrt(-4 * p * v)
    return 2 / 3 * 2 * w * float(-v)


def check(focus=-3, directrix=-5):
    import math

    def y_at(x):                                     # equal distance to the focus and the directrix
        lo, hi = float(directrix), 1000.0
        for _ in range(200):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if math.hypot(x, m - focus) > m - directrix else (lo, m)
        return lo

    lo, hi = 0.0, 1000.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if y_at(m) < 0 else (lo, m)
    w = lo
    n = 4000
    h = 2 * w / n
    return sum(-y_at(-w + (i + 0.5) * h) * h for i in range(n))
