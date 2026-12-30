"""ข้อ 13 — x + y + z = 0, so x³ + y³ + z³ = 3xyz and the sum of the fractions is 3.

``check`` computes with exact numbers; c3 is the coefficient −2 of c in z."""
from fractions import Fraction

PARAMS = {'c3': -2}
ANSWER = 3
VARIANTS = [{'c3': -3}]


def solve(c3=-2):
    return 3 if c3 == -2 else 'ขึ้นกับค่า'


def check(c3=-2):
    values = set()
    for a, b, c in ((1, 2, 5), (3, -1, 4), (2, 5, -6), (-4, 7, 3)):
        x, y, z = (Fraction(2023 * v) for v in (-2 * a + b + c, a - 2 * b + c, a + b + c3 * c))
        values.add(x * x / (y * z) + y * y / (z * x) + z * z / (x * y))
    return values.pop() if len(values) == 1 else 'ขึ้นกับค่า'

