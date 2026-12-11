"""ข้อ 28 — f ≤ 1 everywhere, while f ≥ −(x − 1)² + 1, which reaches 1 at x = 1; so f(1) = 1 is f's maximum and
f = a(x − 1)² + 1. Through (0, 1/2): a = −1/2, so f(−1) = −1 and the curve passes (−1, −1).

The answer is the option point on the curve. ``solve`` uses the vertex form; ``check`` fits the parabola
through (0, y0), (1, 1) and its mirror (2, y0), then tests each option and the sandwich on a grid."""

from fractions import Fraction

OPTIONS = ((-1, 0), (-1, -1), (-2, 0), (-2, -2), (3, -2))
PARAMS = {'y0': Fraction(1, 2), 'options': OPTIONS}
ANSWER = (-1, -1)
VARIANTS = [{'y0': Fraction(3, 4), 'options': ((-1, 0), (4, 0), (2, 1))},
            {'y0': 0, 'options': ((-1, -3), (4, -3), (-1, -2))},
            {'y0': Fraction(1, 4), 'options': ((-1, -2), (3, -5), (4, -5))}]


def solve(y0=Fraction(1, 2), options=OPTIONS):
    a = Fraction(y0) - 1
    hits = [p for p in options if a * (p[0] - 1) ** 2 + 1 == p[1]]
    return hits[0] if len(hits) == 1 else None


def check(y0=Fraction(1, 2), options=OPTIONS):
    # f(x) = Ax² + Bx + C through (0, y0), (1, 1), (2, y0)
    C = Fraction(y0)
    A = (Fraction(y0) - 2 + C) / 2                   # from f(2) − 2f(1) + f(0) = 2A
    B = 1 - A - C
    f = lambda x: A * x * x + B * x + C
    for i in range(-80, 81):
        x = Fraction(i, 8)
        assert -(x - 1) ** 2 + 1 <= f(x) <= 1
    hits = [p for p in options if f(p[0]) == p[1]]
    return hits[0] if len(hits) == 1 else None
