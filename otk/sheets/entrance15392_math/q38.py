"""ข้อ 38 — The wider group has the higher 95th percentile, and the whole class lies between the two: x₃ < x₁ < x₂.

``check`` finds the three percentiles on the normal curves."""
from math import erf, sqrt

PARAMS = {'men': 4, 'women': 3}
ANSWER = '4'
VARIANTS = [{'men': 3, 'women': 4}]


def solve(men=4, women=3):
    return '4' if men > women else 'ไม่มี'       # otherwise x₂ < x₁ < x₃


def check(men=4, women=3):
    def p95(sds):
        lo, hi = 0.0, 50.0
        for _ in range(80):
            m = (lo + hi) / 2
            share = sum((1 + erf(m / s / sqrt(2))) / 2 for s in sds) / len(sds)
            lo, hi = (m, hi) if share < 0.95 else (lo, m)
        return lo
    a, b, c = p95((men, women)), p95((men,)), p95((women,))
    t = (a < b < c, a < c < b, b < c < a, c < a < b)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v) or 'ไม่มี'
