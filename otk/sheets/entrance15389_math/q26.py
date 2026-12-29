"""ข้อ 26 — the parabola is y = 1 − x²: 2 − 2/3.

``check`` finds the curve from the equal distances and adds strips."""
from fractions import Fraction as F

PARAMS = {'d': F(5, 4)}                         # the directrix
ANSWER = F(4, 3)
TOL = 1e-6
VARIANTS = [{'d': F(3, 2)}, {'d': F(2)}]


def solve(d=F(5, 4)):
    return 2 - F(2, 3) / (4 * (d - 1))


def check(d=F(5, 4)):
    d = float(d)

    def y(x):
        lo, hi = -10.0, 1.0
        for _ in range(60):
            m = (lo + hi) / 2                   # below the curve the focus (0, 2 − d) is nearer than the directrix
            lo, hi = (m, hi) if (x * x + (m - 2 + d) ** 2) ** 0.5 < d - m else (lo, m)
        return lo
    n = 50
    return sum((y(-1 + i / n * 2) + 4 * y(-1 + (2 * i + 1) / n) + y(-1 + (i + 1) / n * 2)) / 6 * 2 / n for i in range(n))
