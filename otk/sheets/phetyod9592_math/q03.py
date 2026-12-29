"""ข้อ 3 — The nested fraction simplifies to (3x + 5)/(2x + 3) = 1, so x = −2.

Strictly, x = −2 makes the second denominator 0; the value 1 is the limit there. ``check`` undoes the layers, with 1/0 = ∞."""
from fractions import Fraction

PARAMS = {'r': 1}
ANSWER = -2
VARIANTS = [{'r': 3}]


def solve(r=1):
    return Fraction(3 * r - 5, 3 - 2 * r)


def check(r=1):
    y = Fraction(r)
    for _ in range(3):
        # y = 1 + 1/z, so z = 1/(y − 1)
        y = Fraction(0) if y is None else None if y == 1 else 1 / (y - 1)
    x = y - 1

    def value(t):
        return 1 + 1 / (1 + 1 / (1 + 1 / (1 + t)))
    assert abs(value(float(x) + 1e-7) - r) < 1e-5
    return x
