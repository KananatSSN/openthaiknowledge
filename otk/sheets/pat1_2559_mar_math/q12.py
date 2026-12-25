"""ข้อ 12 — (3 − x) + (2x − 1) = x + 2, so squaring leaves √((3 − x)(2x − 1)) > 0: ½ < x < 3, inside |x − 1| < 2.

f and g hold (coefficient, constant) of the two right-hand radicands; the left one is their sum. The answer is the two
ends. ``check`` scans the printed inequality."""
import math
from fractions import Fraction

PARAMS = {'f': (-1, 3), 'g': (2, -1)}
ANSWER = (0.5, 3)
TOL = 1e-6
VARIANTS = [{'f': (-1, 5)}, {'g': (4, 2)}, {'f': (-2, 9), 'g': (3, 6)}]


def solve(f, g):
    return Fraction(-g[1], g[0]), Fraction(-f[1], f[0])


def check(f, g):
    def holds(x):
        u, v = f[0] * x + f[1], g[0] * x + g[1]
        return min(u, v, u + v) >= 0 and math.sqrt(u + v) < math.sqrt(u) + math.sqrt(v)
    xs = [-20 + k / 50 + 0.0007 for k in range(2000)]
    ends = []
    for a, b in zip(xs, xs[1:]):
        if holds(a) != holds(b):
            left = holds(a)
            for _ in range(40):
                m = (a + b) / 2
                a, b = (m, b) if holds(m) == left else (a, m)
            ends.append(a)
    return tuple(ends) if len(ends) == 2 else None
