"""ข้อ 45 — −3/4 + 64/512 = −3/4 + 1/8 = −5/8.

(−x³)^(1/3)/(−y⁵)^(2/5) + z²/(z²)^(3/2) with x = 3, y = 2, z = 8. ``check`` takes real roots of the
printed powers."""
from fractions import Fraction

PARAMS = {'x': 3, 'y': 2, 'z': 8}
ANSWER = Fraction(-5, 8)
VARIANTS = [{'x': 5}, {'z': 4}, {'y': 3, 'z': 2}]


def solve(x=3, y=2, z=8):
    return Fraction(-x, y * y) + Fraction(1, z)


def check(x=3, y=2, z=8):
    def odd_root(v, n):
        return -((-v) ** (1 / n)) if v < 0 else v ** (1 / n)

    return odd_root(-x ** 3, 3) / odd_root(-y ** 5, 5) ** 2 + z ** 2 / (z ** 2) ** 1.5
