"""ข้อ 22 — log₂(2 − √3) = −log₂(2 + √3) < 0, so x² − 2x − 16 > −1: x < −3 or x > 5.

The quadratic is x² − bx − c and the surds are n ∓ √(n² − 1). The answer is the two ends. ``check`` scans the printed
inequality."""
import math

PARAMS = {'b': 2, 'c': 16, 'n': 2}
ANSWER = (-3, 5)
TOL = 1e-7
VARIANTS = [{'c': 9}, {'b': 5, 'c': 15}, {'b': -1, 'c': 13, 'n': 3}]


def solve(b, c, n):
    r = math.sqrt(b * b + 4 * (c - 1))
    return (b - r) / 2, (b + r) / 2


def check(b, c, n):
    s = math.sqrt(n * n - 1)
    g = lambda x: math.log2(n + s) - (x * x - b * x - c) * math.log2(n - s)
    xs = [-20 + k / 50 + 0.0007 for k in range(2000)]
    ends = []
    for p, q in zip(xs, xs[1:]):
        if g(p) * g(q) < 0:
            for _ in range(60):
                m = (p + q) / 2
                p, q = (m, q) if g(m) * g(p) > 0 else (p, m)
            ends.append(p)
    assert len(ends) == 2 and g(-19) > 0 > g(sum(ends) / 2)
    return tuple(ends)
