"""ข้อ 29 — BDₖ² = (k/10)²AB² + (1 − k/10)²BC², which add to 285/100.

``check`` measures the distances for several triangles; n is the number of parts 10."""
from fractions import Fraction
from math import cos, sin

PARAMS = {'n': 10}
ANSWER = 285
VARIANTS = [{'n': 5}]


def solve(n=10):
    return 100 * Fraction(sum(k * k for k in range(1, n)), n * n)


def check(n=10):
    out = set()
    for t in (0.3, 0.7, 1.2):
        A, C = complex(0, sin(t)), complex(cos(t), 0)
        out.add(round(100 * sum(abs(C + (A - C) * k / n) ** 2 for k in range(1, n)), 8))
    return out.pop() if len(out) == 1 else None

