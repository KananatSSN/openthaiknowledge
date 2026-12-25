"""ข้อ 14 — (x − 2y)² = xy gives (x − y)(x − 4y) = 0, and x > 2y leaves x = 4y: 16 + 1 = 17.

The 2 before y is ``m``. ``check`` puts y = 3 and scans the printed equation."""
import math

PARAMS = {'m': 2}
ANSWER = 17
TOL = 1e-6
VARIANTS = [{'m': 6}, {'m': 1}, {'m': 3}]


def solve(m):
    t = (2 * m + 1 + math.sqrt(4 * m + 1)) / 2           # t² − (2m + 1)t + m² = 0, t > m
    return t * t + 1


def check(m):
    y = 3.0
    g = lambda x: 2 * math.log2(x - m * y) + math.log(x, 0.5) + math.log(y, 0.5)
    xs = [m * y + 0.001 + k / 100 for k in range(6000)]
    roots = []
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(60):
                c = (a + b) / 2
                a, b = (c, b) if g(c) * g(a) > 0 else (a, c)
            roots.append(a)
    return (roots[0] / y) ** 2 + 1 if len(roots) == 1 else None
