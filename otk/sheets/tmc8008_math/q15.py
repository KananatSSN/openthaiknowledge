"""ข้อ 15 — x + y + z = 0, so 2(xy + yz + zx) = −(x² + y² + z²) and the ratio is −1/2.

The answer is None when the ratio changes; ``check`` puts numbers in; k is the coefficient −2."""
from fractions import Fraction

PARAMS = {'k': -2}
ANSWER = -0.5
VARIANTS = [{'k': 1}]


def solve(k=-2):
    # x = (k − 1)a + s with s = a + b + c: for k = −2 the sum is 0, for k = 1 all three are equal
    return {-2: -0.5, 1: 1.0}.get(k)


def check(k=-2):
    found = set()
    for a, b, c in ((1, 2, 4), (3, -1, 7), (-5, 2, 1)):
        x, y, z = (2023 * v for v in (k * a + b + c, a + k * b + c, a + b + k * c))
        found.add(Fraction(x * y + y * z + z * x, x * x + y * y + z * z))
    return float(found.pop()) if len(found) == 1 else None

