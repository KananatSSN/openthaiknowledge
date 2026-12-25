"""ข้อ 16 — g(x) = 2x − 4 and g(2) = 0. 2f′(0) = 2/√9, so f′(0) = ⅓ and the perpendicular has slope −3: 3x + y − 5 = 0.

(f ∘ g)(x) = √(x² + k) and g(x) = 2x − m. The answer is the slope of the perpendicular. ``check`` differentiates f
numerically."""
import math

PARAMS = {'k': 5, 'm': 4}
ANSWER = -3
TOL = 1e-6
VARIANTS = [{'k': 12}, {'m': 8, 'k': 9}, {'m': -4}]


def solve(k, m):
    x = m / 2
    return -2 * math.sqrt(x * x + k) / x


def check(k, m):
    integral = lambda x: x * x - m * x
    h = 1e-4
    g = lambda x: (integral(x + h) - integral(x - h)) / (2 * h)

    def f(t):                                            # the x with g(x) = t
        lo, hi = -100.0, 100.0
        for _ in range(60):
            x = (lo + hi) / 2
            lo, hi = (x, hi) if g(x) < t else (lo, x)
        return math.sqrt(lo * lo + k)
    return -1 / ((f(0.01) - f(-0.01)) / 0.02 * 4 - (f(0.02) - f(-0.02)) / 0.04) * 3
