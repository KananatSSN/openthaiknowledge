"""ข้อ 21 — g′ = 2ff′. For x < 2: 2(4x − 8)·4 = 32x − 64 = −8 gives x = 7/4 (< 2). For x ≥ 2, f = x² − 4 ≥ 0 and f′ = 2x > 0,
so g′ ≥ 0 there. So c = 7/4.

The answer is c with g′(c) = target. ``check`` differentiates g numerically on a fine grid and bisects."""

from fractions import Fraction

PARAMS = {'target': -8}
ANSWER = Fraction(7, 4)
TOL = 1e-6
VARIANTS = [{'target': -32}, {'target': -60}, {'target': -2}]


def solve(target=-8):
    assert target < 0
    c = Fraction(target + 64, 32)
    return c if c < 2 else None


def check(target=-8):
    f = lambda x: 4 * x - 8 if x < 2 else x * x - 4
    g = lambda x: f(x) ** 2
    h = 1e-6
    d = lambda x: (g(x + h) - g(x - h)) / (2 * h) - target
    hits = []
    xs = [-10 + i * 0.01 for i in range(2001)]
    for a, b in zip(xs, xs[1:]):
        if abs(a - 2) < 0.02 or abs(b - 2) < 0.02:
            continue
        if d(a) * d(b) < 0:
            for _ in range(60):
                m = (a + b) / 2
                a, b = (a, m) if d(a) * d(m) <= 0 else (m, b)
            hits.append(a)
    return hits[0] if len(hits) == 1 else None
