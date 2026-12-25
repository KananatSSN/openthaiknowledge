"""ข้อ 6 — with s = ∛x and t = ∛y: s² + st + t² = 1, which has a real t only for 3s² ≤ 4. The largest x is (2/√3)³ = 8/(3√3).

``k`` = 1 is the factor of the cube roots. ``check`` finds the highest value of y − k∛y for y < 0 and where x > 0 reaches it."""
import math

PARAMS = {'k': 1}
ANSWER = 8 / (3 * math.sqrt(3))
TOL = 1e-6
VARIANTS = [{'k': 3}, {'k': 2}, {'k': 12}]


def solve(k):
    return (4 * k / 3) ** 1.5


def check(k):
    f = lambda s: s ** 3 - k * s
    lo, hi = -math.sqrt(k), 0.0
    for _ in range(200):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (a, hi) if f(a) < f(b) else (lo, b)
    top = f(lo)
    lo, hi = math.sqrt(k), 10 * k
    for _ in range(200):
        s = (lo + hi) / 2
        lo, hi = (s, hi) if f(s) < top else (lo, s)
    return lo ** 3
