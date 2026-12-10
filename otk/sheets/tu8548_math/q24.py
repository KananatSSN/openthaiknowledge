"""ข้อ 24 — the vertex is on the x-axis when (3k + 1)² − 4k(2k + 2) = (k − 1)² = 0, so k = 1 and k² + k + 1 = 3.

The answer is k² + k + 1. The parabola is kx² + (ak + 1)x + bk + 2. ``check`` scans k for a vertex height of zero."""

from fractions import Fraction

PARAMS = {'a': 3, 'b': 2}
ANSWER = 3
VARIANTS = [{'a': 5, 'b': 6}, {'a': 6, 'b': 8}, {'a': 2, 'b': 0}]


def solve(a=3, b=2):
    # (ak + 1)^2 - 4k(bk + 2) = (a^2 - 4b) k^2 + (2a - 8) k + 1
    A2, B2 = Fraction(a * a - 4 * b), Fraction(2 * a - 8)
    ks = []
    if A2 == 0:
        ks = [Fraction(-1) / B2]
    else:
        d = B2 * B2 - 4 * A2
        assert d >= 0
        import math
        r = Fraction(math.isqrt(d.numerator), math.isqrt(d.denominator))
        assert r * r == d
        ks = sorted({(-B2 + r) / (2 * A2), (-B2 - r) / (2 * A2)} - {0})
    assert len(ks) == 1
    k = ks[0]
    v = k * k + k + 1
    return int(v) if v.denominator == 1 else float(v)


def check(a=3, b=2):
    best = []
    for i in range(-40000, 40001):
        k = i / 1000
        if k == 0:
            continue
        h = -(a * k + 1) / (2 * k)
        y = k * h * h + (a * k + 1) * h + b * k + 2
        if abs(y) < 1e-9:
            best.append(k)
    k = best[0]
    v = k * k + k + 1
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
