"""ข้อ 33 — f′g + fg′ + h′ = 2 + 2 + 2 = 6.

``f``, ``g`` and ``h`` are (value, derivative) at 1. ``check`` uses straight lines with these values."""
from fractions import Fraction

PARAMS = {'f': (1, 2), 'g': (1, 2), 'h': (1, 2)}
ANSWER = 6
VARIANTS = [{'f': (3, 2)}, {'g': (0, -1)}, {'h': (5, 0)}]


def solve(f, g, h):
    return f[1] * g[0] + f[0] * g[1] + h[1]


def check(f, g, h):
    e = Fraction(1, 100)
    line = lambda p, x: p[0] + p[1] * x
    F = lambda x: line(f, x) * line(g, x) + line(h, x)
    return (F(e) - F(-e)) / (2 * e)
