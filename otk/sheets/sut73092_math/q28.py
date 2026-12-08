"""ข้อ 28 — r₁ + r₂ = a + 2b sin θ = 1 + 2 sin θ (a = b = 1).

The answer is the coefficients of (1, sin θ): (1, 2). No printed option equals 1 + 2 sin θ.
``check`` finds, at sample angles, where each circle is crossed (bisection) and fits the sum.
"""

import math

from otk.sheets._shared.calculus import project

PARAMS = {"a": 1.0, "b": 1.0}
ANSWER = (1.0, 2.0)
VARIANTS = [{"b": 2.0}, {"a": math.sqrt(2)}, {"a": 1.5, "b": 1.0}]
TOL = 1e-9
NOTE = "r₁ + r₂ = 1 + 2 sin θ is not among the printed options; the key leaves the item blank."


def solve(a=1.0, b=1.0):
    return (a, 2 * b)


def _cross(f, hi):
    lo = 1e-12
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    return (lo + hi) / 2


def check(a=1.0, b=1.0):
    ts = [0.8, 1.0, 1.2, 1.4]
    sums = []
    for t in ts:
        s = math.sin(t)
        inner = _cross(lambda r: r * r - a * a, 10 * (a + b))
        outer = _cross(lambda r: r * r - 2 * b * r * s, 10 * (a + b))
        sums.append(inner + outer)
    return project(ts, sums, [lambda t: 1.0, lambda t: math.sin(t)])
