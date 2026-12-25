"""ข้อ 10 — with m = 2x(1 − x): the right side is 2 arctan √m, so (1 + x)/(1 − m) = 2√m/(1 − m) and (1 + x)² = 8x(1 − x):
9x² − 6x + 1 = 0, x = 1/3. cos(π/3) = ½.

The factor 2 in 1/(2x) and 2x(1 − x) is ``k``; the answer is cos πx for the largest x in (0, 1). For k ≥ 4 there are also
the x with kx(1 − x) = 1, where both sides are 90°. ``check`` looks for the x where
the difference of the sides is 0."""
import math

PARAMS = {'k': 2}
ANSWER = 0.5
TOL = 1e-6
VARIANTS = [{'k': 3}, {'k': 4}, {'k': 6}]


def solve(k):
    x = 1 / (k + 1)                                      # (1 + (k − 1)x)² = 4kx(1 − x) is ((k + 1)x − 1)² = 0
    if k >= 4:
        x = max(x, (1 + math.sqrt(1 - 4 / k)) / 2)
    return math.cos(math.pi * x)


def check(k):
    def g(x):
        m = k * x * (1 - x)
        return math.atan(1 - x) + math.pi / 2 - math.atan(1 / (k * x)) - 2 * math.acos(1 / math.sqrt(1 + m))
    n = 2000
    xs = [(j + 0.3) / n for j in range(n)]
    best = None
    for a, b, c in zip(xs, xs[1:], xs[2:]):              # a double root shows as a lowest point of |g|
        if abs(g(b)) <= abs(g(a)) and abs(g(b)) <= abs(g(c)):
            lo, hi = a, c
            for _ in range(80):
                p, q = lo + (hi - lo) / 3, hi - (hi - lo) / 3
                lo, hi = (lo, q) if abs(g(p)) < abs(g(q)) else (p, hi)
            if abs(g(lo)) < 1e-9:
                best = lo
    return math.cos(math.pi * best)
