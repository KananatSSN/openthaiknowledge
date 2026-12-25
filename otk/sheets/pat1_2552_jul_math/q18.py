"""ข้อ 18 — (4 − x)² = 2(9 − 4x) gives x² = 2, and both ±√2 are in the domain and in [−2, 2).

9 is ``k``. The answer is the pair of solutions. ``check`` scans the printed equation."""
import math
from fractions import Fraction

PARAMS = {'k': 9}
ANSWER = (-math.sqrt(2), math.sqrt(2))
TOL = 1e-6
VARIANTS = [{'k': 10}, {'k': 12}, {'k': Fraction(17, 2)}]


def solve(k):
    r = math.sqrt(2 * k - 16)
    return tuple(x for x in (-r, r) if k - 4 * x > 0 and x < 4)


def check(k):
    g = lambda x: math.log(4 - x) / math.log(math.sqrt(2)) - math.log2(k - 4 * x) - 1
    top = min(4, float(k) / 4)
    xs = [top - 1e-6 - n * 0.0101 for n in range(1000)][::-1]
    out = []
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(60):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            out.append(a)
    return tuple(out)
