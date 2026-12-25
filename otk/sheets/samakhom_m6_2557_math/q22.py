"""ข้อ 22 — z = 0, or |z| = 1 with z²⁰¹⁵ = 1: 1 + 2015 = 2016 roots.

``n`` is the 2014. ``check`` tests points on the unit circle, four times as close as the roots."""
import cmath
import math

PARAMS = {'n': 2014}
ANSWER = 2016
VARIANTS = [{'n': 2}, {'n': 5}, {'n': 100}]


def solve(n):
    return n + 2


def check(n):
    ring = (cmath.exp(2j * math.pi * k / (4 * (n + 1))) for k in range(4 * (n + 1)))
    return 1 + sum(abs(z.conjugate() ** n - z) < 1e-6 for z in ring)
