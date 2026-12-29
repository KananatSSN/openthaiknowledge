"""ข้อ 15 — u × v = (1, −8, −5); its product with (4, 3, a) is −20 − 5a = 0, so a = −4.

``check`` uses the 3 × 3 determinant, which is linear in a."""
from fractions import Fraction

PARAMS = {'x': 4, 'y': 3}
ANSWER = -4
VARIANTS = [{'x': 3, 'y': 1}, {'x': -2}, {'y': -5}]


def solve(x=4, y=3):
    return Fraction(x - 8 * y, 5)


def check(x=4, y=3):
    def det(a):
        (p, q, r), (s, t, u), (v, w, z) = (2, -1, 2), (-1, -2, 3), (x, y, a)
        return p * (t * z - u * w) - q * (s * z - u * v) + r * (s * w - t * v)
    return Fraction(-det(0), det(1) - det(0))
