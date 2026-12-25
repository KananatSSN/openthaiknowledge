"""ข้อ 9 — with z = a + bi: −5b = −45, b = 9, and √(a² + 81) − a = 3 gives a = 12: |z̄|² = 225.

The right side is p − qi. ``check`` finds a by bisection and puts z back into the equation."""
import math
from fractions import Fraction

PARAMS = {'p': 3, 'q': 45}
ANSWER = 225
TOL = 1e-6
VARIANTS = [{'p': 1, 'q': 25}, {'p': 5}, {'p': 2, 'q': -30}]


def solve(p, q):
    b = Fraction(q, 5)
    a = (b * b - p * p) / (2 * p)
    return a * a + b * b


def check(p, q):
    b = q / 5
    lo, hi = -1000.0, 1000.0
    for _ in range(100):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if math.hypot(a, b) - a > p else (lo, a)
    z = complex(lo, b)
    assert abs(abs(z) + 2 * z.conjugate() - 3 * z - complex(p, -q)) < 1e-6
    return abs(z) ** 2
