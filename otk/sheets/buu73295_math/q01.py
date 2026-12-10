"""ข้อ 1 — f = −x³ + 6x − 10 on [1, b] (b = 5): f′ = 6 − 3x² = 0 at x = √2; f(1) = −5, f(√2) = 4√2 − 10, f(5) = −105:
max 4√2 − 10 at x = √2, min −105 at x = 5.

The answer is (max, where, min, where). ``check`` scans a fine grid and refines the best points by golden-section search.
"""

import math

PARAMS = {"b": 5.0}
ANSWER = (4 * math.sqrt(2) - 10, math.sqrt(2), -105.0, 5.0)
VARIANTS = [{"b": 2.0}, {"b": 1.2}, {"b": 3.0}]
TOL = 1e-8


def f(x):
    return -x ** 3 + 6 * x - 10


def solve(b=5.0):
    cands = [1.0, b] + ([math.sqrt(2)] if 1 <= math.sqrt(2) <= b else [])
    hi = max(cands, key=f)
    lo = min(cands, key=f)
    return (f(hi), hi, f(lo), lo)


def check(b=5.0):
    def refine(g, x):
        a, c = max(1.0, x - 0.01), min(b, x + 0.01)
        for _ in range(200):
            m1, m2 = a + (c - a) / 3, c - (c - a) / 3
            a, c = (m1, c) if g(m1) < g(m2) else (a, m2)
        return (a + c) / 2

    xs = [1 + (b - 1) * i / 4000 for i in range(4001)]
    hi = refine(f, max(xs, key=f))
    lo = refine(lambda x: -f(x), min(xs, key=f))
    return (f(hi), hi, f(lo), lo)
