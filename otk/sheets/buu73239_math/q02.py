"""ข้อ 2 — y″ − 2y′ + 5y = 0: r² − 2r + 5 = 0, r = 1 ± 2i: y = eˣ(C₁cos 2x + C₂sin 2x).

The answer is the basis as in ข้อ 1. ``solve`` uses the quadratic formula; ``check`` numpy's roots.
"""

import math

from ._roots import from_poly, from_roots

PARAMS = {"c": (1.0, -2.0, 5.0)}
ANSWER = ((0.0, 1.0, 2.0),)
VARIANTS = [{"c": (1.0, -3.0, 2.0)}, {"c": (1.0, 2.0, 1.0)}, {"c": (2.0, 0.0, 8.0)}]
TOL = 1e-5


def solve(c=(1.0, -2.0, 5.0)):
    a, b, k = c
    disc = b * b - 4 * a * k
    if disc < 0:
        re, im = -b / (2 * a), math.sqrt(-disc) / (2 * a)
        return from_roots([(re, im), (re, -im)])
    return from_roots([((-b + s * math.sqrt(disc)) / (2 * a), 0.0) for s in (1, -1)])


def check(c=(1.0, -2.0, 5.0)):
    return from_poly(c)
