"""ข้อ 28 — g + h = 2 and g² − h² + 8 = 4x, so g − h = 2x − 4: g(x) = x − 1, h(x) = 3 − x and g(h(1)) = g(2) = 1.

1 is ``x``. ``check`` solves the two equations at each point by trial."""
from fractions import Fraction

PARAMS = {'x': 1}
ANSWER = 1
VARIANTS = [{'x': 0}, {'x': 5}, {'x': -3}]


def solve(x):
    return (3 - x) - 1


def check(x):
    def at(t):                                            # (g(t), h(t))
        for k in range(-200, 201):
            g = Fraction(k, 2)
            h = 1 - g + 1
            if (g * g + 4) - (h * h - 4) == 4 * t:
                return g, h
    return at(at(x)[1])[0]
