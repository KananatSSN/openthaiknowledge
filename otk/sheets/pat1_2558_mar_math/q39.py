"""ข้อ 39 — with u = √(x − 1), v = √(2 − x), u² + v² = 1: (u − v)(2v − u) = 2(u − v). So u = v, x = 3/2, or 2v − u = 2, x = 1.
25·1 + 58·3/2 = 112.

The domain is [s, s + 1], s = 1 as printed (the 3 is s + 2); ``weights`` are 25 and 58. ``check`` scans the domain and tests
its ends."""
import math
from fractions import Fraction

PARAMS = {'s': 1, 'weights': (25, 58)}
ANSWER = 112
TOL = 1e-6
VARIANTS = [{'s': 4}, {'weights': (3, 2)}, {'s': -2, 'weights': (1, 10)}]


def solve(s, weights):
    return weights[0] * s + weights[1] * (s + Fraction(1, 2))


def check(s, weights):
    def g(x):
        u, v = max(0.0, x - s), max(0.0, s + 1 - x)
        return x + 3 * math.sqrt(u * v) - (s + 2) - 2 * math.sqrt(u) + 2 * math.sqrt(v)
    roots = [x for x in (s, s + 1) if abs(g(x)) < 1e-12]
    xs = [s + (k + 0.37) / 1000 for k in range(1000)]
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(60):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            roots.append(a)
    return weights[0] * min(roots) + weights[1] * max(roots)
