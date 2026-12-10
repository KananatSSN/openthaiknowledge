"""ข้อ 24 — (a + bi)(3 + 4i) = 1 gives a + bi = (3 − 4i)/25, so a + b = −1/25.

The answer is a + b. ``solve`` uses the conjugate; ``check`` solves 3a − 4b = 1, 4a + 3b = 0 by Cramer's rule."""

from fractions import Fraction

PARAMS = {'z': (3, 4)}
ANSWER = -1 / 25
VARIANTS = [{'z': (1, 1)}, {'z': (4, -3)}, {'z': (5, 12)}]
TOL = 1e-15


def solve(z=(3, 4)):
    x, y = z
    return float(Fraction(x - y, x * x + y * y))


def check(z=(3, 4)):
    x, y = z
    det = x * x + y * y
    a = Fraction(x, det)
    b = Fraction(-y, det)
    assert a * x - b * y == 1 and a * y + b * x == 0
    return float(a + b)
