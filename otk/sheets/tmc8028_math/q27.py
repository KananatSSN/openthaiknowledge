"""ข้อ 27 — G is 2/3 of the height above AB, so F is twice the height above AB and FDC is as high as the trapezium: 2568/3 = 856.

``check`` uses coordinates; k is the 2 in FG = 2GE."""
from fractions import Fraction

PARAMS = {'k': 2}
ANSWER = 856
VARIANTS = [{'k': 3}]


def solve(k=2):
    # the height of F is (1 + k) · 2/3, of which 1 lies below DC; the trapezium counts 3 and the triangle that height
    return float(Fraction(2568, 3) * (Fraction(2, 3) * (1 + k) - 1))


def check(k=2):
    a, b, c, d = (0, 0), (4, 0), (3, 1), (1, 1)
    e = (2, 0)
    # G on AC and BD
    s = Fraction(4 * 1, 3 * 1 + 3)
    g = (c[0] * s, c[1] * s)
    assert (g[0] - b[0]) * (d[1] - b[1]) == (g[1] - b[1]) * (d[0] - b[0])
    f = (g[0] + k * (g[0] - e[0]), g[1] + k * (g[1] - e[1]))

    def area(*p):
        return abs(sum(u[0] * v[1] - u[1] * v[0] for u, v in zip(p, p[1:] + p[:1]))) / Fraction(2)
    return float(area(f, d, c) / area(a, b, c, d) * 2568)

