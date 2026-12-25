"""ข้อ 22 — the left side is at most π and the right side at least π: x + aₙ₊₁ = 1 and x + aₙ = −1. So aₙ = 2n − 1 and the sum is ½.

``first`` is a₁ = 1. ``check`` finds each step from the equation and adds the terms, allowing for the tail."""
import math
from fractions import Fraction

PARAMS = {'first': 1}
ANSWER = Fraction(1, 2)
TOL = 1e-6
VARIANTS = [{'first': 2}, {'first': 3}, {'first': 5}]


def solve(first):
    return Fraction(1, 2 * first)


def check(first):
    # u = x + aₙ₊₁ and v = x + aₙ: which grid points solve the equation?
    G = [k / 100 for k in range(-100, 101)]
    steps = {u - v for u in G for v in G if abs(2 * math.asin(u) - 2 * math.pi + math.acos(v)) < 1e-9}
    assert len(steps) == 1
    d = steps.pop()
    a, total, at = first, 0, {}
    for n in range(1, 20001):
        total += 1 / (a * (a + d))
        a += d
        if n in (10000, 20000):
            at[n] = total
    return 2 * at[20000] - at[10000]
