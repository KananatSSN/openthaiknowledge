"""ข้อ 37 — both sides have the same sum of squares, 7x − 2, so the products agree: (3x − 5)(4x + 3) = (2x − 3)(5x + 1),
x² + x − 6 = 0. Only x = 2 fits, and x² = 4.

``lines`` holds (coefficient, constant) for the four radicands, left pair first. ``check`` scans the printed equation."""
import math
from fractions import Fraction

PARAMS = {'lines': ((3, -5), (4, 3), (2, -3), (5, 1))}
ANSWER = 4
TOL = 1e-7
VARIANTS = [{'lines': ((1, 1), (5, 1), (2, -2), (4, 4))}, {'lines': ((1, 0), (8, 1), (3, -2), (6, 3))},
            {'lines': ((1, -4), (3, 1), (2, -9), (2, 6))}]


def solve(lines):
    (a, b), (c, d), (e, f), (g, h) = lines
    assert (a + c, b + d) == (e + g, f + h)
    A, B, C = a * c - e * g, a * d + b * c - e * h - f * g, b * d - f * h
    r = math.isqrt(B * B - 4 * A * C)
    roots = {Fraction(-B + r, 2 * A), Fraction(-B - r, 2 * A)}
    return sum(x * x for x in roots if all(p * x + q >= 0 for p, q in lines))


def check(lines):
    start = max(-q / p for p, q in lines)
    root = [lambda x, p=p, q=q: math.sqrt(max(0.0, p * x + q)) for p, q in lines]
    g = lambda x: root[0](x) + root[1](x) - root[2](x) - root[3](x)
    xs = [start + k / 200 + 0.0003 for k in range(6000)]
    total = 0
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(70):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            total += a * a
    return total
