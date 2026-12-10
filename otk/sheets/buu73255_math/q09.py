"""ข้อ 9 — L{f} by definition, f = a on [0, c), e^{bt} for t ≥ c (a = 2, c = 4, b = 3):
F(s) = a(1 − e^{−cs})/s + e^{−c(s−b)}/(s − b), s > b.

The answer is F at s = b + 1, b + 2, b + 3 (as numbers). ``check`` integrates f(t)e^{−st} numerically, cut at t = c.
"""

import math

from ._lap import transform

PARAMS = {"a": 2.0, "c": 4.0, "b": 3.0}
ANSWER = tuple(2 * (1 - math.exp(-4 * s)) / s + math.exp(-4 * (s - 3)) / (s - 3) for s in (4.0, 5.0, 6.0))
VARIANTS = [{"a": -1.0}, {"c": 1.0}, {"b": 1.0, "c": 2.0}]
TOL = 1e-8


def solve(a=2.0, c=4.0, b=3.0):
    return tuple(a * (1 - math.exp(-c * s)) / s + math.exp(-c * (s - b)) / (s - b) for s in (b + 1, b + 2, b + 3))


def check(a=2.0, c=4.0, b=3.0):
    def f(t):
        return a if t < c else math.exp(b * t)

    return tuple(transform(f, s, (c,)) for s in (b + 1, b + 2, b + 3))
