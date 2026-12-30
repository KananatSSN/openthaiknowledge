"""ข้อ 15 — a² − bc = b² − ca = c² − ab = K, so x, y, z are 2023K/bc, … with the sum 0; then x³ + y³ + z³ = 3xyz and
x² + y² + z² = −2(xy + yz + zx): −3/2.

``check`` computes with exact numbers; square = False leaves out the denominator x² + y² + z²."""
from fractions import Fraction

PARAMS = {'square': True}
ANSWER = -3 / 2
VARIANTS = [{'square': False}]


def solve(square=True):
    # without the denominator x² + y² + z² the value is 3(xy + yz + zx), which depends on a, b, c
    return -3 / 2 if square else 'ขึ้นกับค่า'


def check(square=True):
    values = set()
    for a, b in ((1, 2), (3, -1), (2, 5), (-4, 7)):
        c = -a - b
        x, y, z = (2023 * (Fraction(p * p, q * r) - 1) for p, q, r in ((a, b, c), (b, c, a), (c, a, b)))
        values.add((x ** 3 + y ** 3 + z ** 3) / (x * x + y * y + z * z if square else 1) * (1 / x + 1 / y + 1 / z))
    return float(values.pop()) if len(values) == 1 else 'ขึ้นกับค่า'
