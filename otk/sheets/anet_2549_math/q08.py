"""ข้อ 8 — sin θ + cos θ = sin θ cos θ; with m = sin 2θ: 1 + m = m²/4, and |m| ≤ 1 leaves m = 2 − 2√2.

The 1 on the right is ``k``. ``check`` finds θ between 90° and 180° by bisection."""
import math
from fractions import Fraction

PARAMS = {'k': 1}
ANSWER = 2 * (1 - math.sqrt(2))
VARIANTS = [{'k': 2}, {'k': Fraction(1, 2)}, {'k': Fraction(3, 2)}]


def solve(k):
    return 2 * (1 - math.sqrt(1 + k * k)) / (k * k)


def check(k):
    lo, hi = math.pi / 2, math.pi
    for _ in range(200):
        t = (lo + hi) / 2
        s, c = math.sin(t), math.cos(t)
        lo, hi = (t, hi) if s + c > k * s * c else (lo, t)
    assert abs(1 / math.cos(lo) + 1 / math.sin(lo) - k) < 1e-6
    return math.sin(2 * lo)
