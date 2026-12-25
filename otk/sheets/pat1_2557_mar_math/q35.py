"""ข้อ 35 — with s = 2^(sin x): 2s³ − 5s² + 4s − 1 = (s − 1)²(2s − 1), so sin x = 0 or −1: x = 0, π, 3π/2.

``coef`` = (2, 5, 4, 1) for 2s³ − 5s² + 4s = 1. ``check`` looks for the points of the circle where the printed difference comes
down to 0."""
import math
from fractions import Fraction

PARAMS = {'coef': (2, 5, 4, 1)}
ANSWER = 3
VARIANTS = [{'coef': (2, 7, 7, 2)}, {'coef': (1, 6, 11, 6)}, {'coef': (1, 9, 26, 24)}]


def solve(coef):
    a, b, c, d = coef
    roots = {Fraction(p, q) for p in range(1, d + 1) for q in range(1, a + 1)
             if a * p ** 3 - b * p * p * q + c * p * q * q == d * q ** 3}
    levels = [math.log2(s) for s in roots]
    return sum(2 if abs(v) < 1 - 1e-12 else 1 for v in levels if abs(v) <= 1 + 1e-12)


def check(coef):
    a, b, c, d = coef

    def g(x):
        s = 2 ** math.sin(x)
        return abs(a * s ** 3 - b * s * s + c * s - d)
    n = 1000
    step = 2 * math.pi / n
    values = [g((k + 0.3) * step) for k in range(n)]
    count = 0
    for k in range(n):
        if values[k] <= values[k - 1] and values[k] < values[(k + 1) % n]:
            lo, hi = (k - 0.7) * step, (k + 1.3) * step
            for _ in range(100):
                p, q = lo + (hi - lo) / 3, hi - (hi - lo) / 3
                lo, hi = (lo, q) if g(p) < g(q) else (p, hi)
            count += g(lo) < 1e-9
    return count
