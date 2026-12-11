"""ข้อ 24 — continuity fixes the ends of g: from the left at −1, |x + 1|/(1 − x²) = −1/(1 − x) → −1/2; from the right
at 2, √(2·2 − 3) = 1. So ∫ g′ = g(2) − g(−1) = 1 + 1/2 = 3/2.

Right piece √(2x − m) beyond x = p. ``check`` evaluates both pieces just outside the joins."""
import math

PARAMS = {'p': 2, 'm': 3}
ANSWER = 1.5
TOL = 1e-6
VARIANTS = [{'m': -5}, {'p': 3, 'm': 5}, {'p': 6}]


def solve(p=2, m=3):
    if 2 * p - m < 0:
        return None
    return math.sqrt(2 * p - m) + 0.5


def check(p=2, m=3):
    left = lambda x: abs(x + 1) / (1 - x * x)
    right = lambda x: math.sqrt(2 * x - m)
    g_lo = left(-1 - 1e-9)
    g_hi = right(p + 1e-12)
    return g_hi - g_lo
