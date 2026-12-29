"""ข้อ 18 — Only the term without (x − 7) survives: 6! · (−1)(−2)(−3)(−4) = 17280.

``check`` differentiates the expanded polynomial."""
from math import factorial

PARAMS = {'x': 7}
ANSWER = 17280
VARIANTS = [{'x': 6}]


def solve(x=7):
    return factorial(x - 1) * factorial(11 - x) * (-1) ** (11 - x)


def check(x=7):
    poly = [1]
    for r in range(1, 12):
        poly = [a - r * b for a, b in zip(poly + [0], [0] + poly)]
    return sum((11 - i) * c * x ** (10 - i) for i, c in enumerate(poly[:-1]))
