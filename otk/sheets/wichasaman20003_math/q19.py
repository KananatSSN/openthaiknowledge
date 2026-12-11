"""ข้อ 19 — with u = 5^(4cos²x) and 5^(4cos 2x) = u²/625: u²/5 = 4u + 25, so u = 25 and cos² x = ½: x = π/4, 3π/4, 5π/4, 7π/4,
a subset of option 3 only.

The answer is the option containing S. ``solve`` uses the reduction to cos² x = ½; ``check`` scans (0, 2π)
for roots of the original equation."""

import math
from fractions import Fraction as F

OPTIONS = {1: (F(1, 8), F(3, 8), F(5, 8), F(10, 8), F(12, 8), F(14, 8)),
           2: (F(1, 6), F(2, 6), F(4, 6), F(7, 6), F(8, 6), F(9, 6)),
           3: (F(1, 4), F(2, 4), F(3, 4), F(5, 4), F(6, 4), F(7, 4)),
           4: (F(1, 6), F(1, 4), F(3, 6), F(3, 4), F(8, 6), F(7, 4)),
           5: (F(1, 3), F(1, 4), F(2, 3), F(3, 4), F(5, 3), F(7, 4))}
PARAMS = {'options': OPTIONS}
ANSWER = 3
VARIANTS = [{'options': {**{k: v for k, v in OPTIONS.items() if k != 3}, 6: (F(1, 2), F(1, 4), F(3, 4), F(5, 4), F(7, 4))}},
            {'options': {1: OPTIONS[1], 2: (F(1, 4), F(3, 4), F(5, 4), F(7, 4))}},
            {'options': {7: OPTIONS[3], 8: OPTIONS[5]}}]


def _pick(sol, options):
    hits = [k for k, s in options.items() if all(any(abs(x - float(t) * math.pi) < 1e-6 for t in s) for x in sol)]
    return hits[0] if len(hits) == 1 else None


def solve(options=OPTIONS):
    sol = [k * math.pi / 4 for k in (1, 3, 5, 7)]     # cos² x = 1/2
    return _pick(sol, options)


def check(options=OPTIONS):
    g = lambda x: 125 * 5 ** (4 * math.cos(2 * x)) - 4 * 5 ** (4 * math.cos(x) ** 2) - 25
    roots, x, step = [], 1e-6, 0.0005
    while x < 2 * math.pi:
        if g(x) * g(x + step) < 0:
            lo, hi = x, x + step
            for _ in range(80):
                mid = (lo + hi) / 2
                lo, hi = (lo, mid) if g(lo) * g(mid) <= 0 else (mid, hi)
            roots.append(lo)
        x += step
    return _pick(roots, options)
