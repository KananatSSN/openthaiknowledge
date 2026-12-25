"""ข้อ 27 — squaring gives 2√((3x + 1)(x − 1)) = 3x + 1, and as 3x + 1 > 0, 4(x − 1) = 3x + 1: x = 5.

The 1 in x − 1 is ``c``, with 7x + 2 − c on the right. ``check`` scans the printed equation."""
import math
from fractions import Fraction

PARAMS = {'c': 1}
ANSWER = 5
TOL = 1e-6
VARIANTS = [{'c': 2}, {'c': Fraction(1, 2)}, {'c': 3}]


def solve(c):
    return 4 * c + 1


def check(c):
    g = lambda x: math.sqrt(3 * x + 1) + math.sqrt(x - c) - math.sqrt(7 * x + 2 - c)
    xs = [float(c) + 0.0007 + k / 50 for k in range(5000)]
    total = 0
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(60):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            total += a
    return total
