"""ข้อ 16 — Half of 1 · (−4) + 7 · 8.

``check`` counts with Pick's rule; c is the point C."""
from fractions import Fraction

PARAMS = {'c': (3, -2)}
ANSWER = 26
VARIANTS = [{'c': (5, -2)}]


def solve(c=(3, -2)):
    x, y = c
    return Fraction(abs((y - 2) + 7 * (x + 5)), 2)


def check(c=(3, -2)):
    p = ((-5, 2), (-4, -5), c)
    turn = lambda a, b, d: (b[0] - a[0]) * (d[1] - a[1]) - (b[1] - a[1]) * (d[0] - a[0])
    inner = edge = 0
    for x in range(-10, 11):
        for y in range(-10, 11):
            s = [turn(p[i - 1], p[i], (x, y)) for i in range(3)]
            inner += all(v > 0 for v in s)
            edge += all(v >= 0 for v in s) and not all(v > 0 for v in s)
    return inner + Fraction(edge, 2) - 1

