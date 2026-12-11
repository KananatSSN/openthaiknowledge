"""ข้อ 4 — arccos t = π/2 − arcsin t, so the equation says arcsin(6x − 1) = arcsin(9x²): 9x² = 6x − 1, (3x − 1)² = 0
and x = 1/3 (where 9x² = 1, still in range).

The answer is x for arccos(ax²) + arcsin(bx − c) = π/2. ``solve`` solves ax² − bx + c = 0 inside the
domain; ``check`` tests the original equation on a fine grid of fractions (the root is a double root,
so there is no sign change to bisect)."""

import math
from fractions import Fraction

PARAMS = {'a': 9, 'b': 6, 'c': 1}
ANSWER = Fraction(1, 3)
VARIANTS = [{'a': 4, 'b': 4, 'c': 1}, {'a': 16, 'b': 8, 'c': 1}, {'a': 1, 'b': 3, 'c': 2}]


def solve(a=9, b=6, c=1):
    d = b * b - 4 * a * c
    r = math.isqrt(d)
    assert r * r == d
    xs = {Fraction(b + s * r, 2 * a) for s in (1, -1)}
    ok = [x for x in xs if abs(a * x * x) <= 1 and abs(b * x - c) <= 1]
    return ok[0] if len(ok) == 1 else None


def check(a=9, b=6, c=1):
    hits = []
    for k in range(-2520, 2521):
        x = Fraction(k, 2520)
        u, v = a * x * x, b * x - c
        if abs(u) <= 1 and abs(v) <= 1 and abs(math.acos(u) + math.asin(v) - math.pi / 2) < 1e-12:
            hits.append(x)
    return hits[0] if len(hits) == 1 else None
