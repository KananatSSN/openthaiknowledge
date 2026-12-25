"""ข้อ 17 — the roots are conjugates, |z|² = z₁z₂ = 4, so (4 + 4)·(3/4) = 6.

The equation is z² − ``b``z + ``c`` = 0. ``check`` uses the roots themselves."""
import cmath
from fractions import Fraction

PARAMS = {'b': 3, 'c': 4}
ANSWER = 6
VARIANTS = [{'b': 1}, {'c': 9}, {'b': -2, 'c': 5}]


def solve(b, c):
    if b * b < 4 * c:
        return 2 * b
    return Fraction(b * (b * b - 2 * c), c)


def check(b, c):
    d = cmath.sqrt(b * b - 4 * c)
    z, w = (b + d) / 2, (b - d) / 2
    return ((abs(z) ** 2 + abs(w) ** 2) * (1 / z + 1 / w)).real
