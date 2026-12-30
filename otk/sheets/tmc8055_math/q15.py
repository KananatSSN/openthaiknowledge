"""ข้อ 15 — 5(4p² − 3pq + 5q²) = 4(2p² + 13pq − 10q²) gives 12t² − 67t + 65 = 0 for t = p/q, with the roots 13/3 and 5/4 and the sum 67/12.

``check`` finds the roots among fractions; m is the coefficient 13."""
from fractions import Fraction

PARAMS = {'m': 13}
ANSWER = Fraction(67, 12)
VARIANTS = [{'m': 12}]


def solve(m=13):
    a, b, c = 20 - 8, -15 - 4 * m, 25 + 40
    return Fraction(-b, a) if b * b >= 4 * a * c else None


def check(m=13):
    def f(t):
        return 5 * (4 * t * t - 3 * t + 5) - 4 * (2 * t * t + m * t - 10)
    total, step = 0.0, 0.01
    for k in range(3000):
        lo, hi = k * step + 0.003, (k + 1) * step + 0.003
        if f(lo) * f(hi) < 0:
            for _ in range(80):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if f(lo) * f(mid) > 0 else (lo, mid)
            total += lo
    return Fraction(total).limit_denominator(1000)

