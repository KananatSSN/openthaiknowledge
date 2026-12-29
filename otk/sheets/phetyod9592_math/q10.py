"""ข้อ 10 — N = (Σxy/xyz)(Σx/xyz)/(Σx · Σxy) = 1/(xyz)², here evaluated at x, y, z = 2, 3, 5.

``check`` evaluates N as printed and rejects the other three expressions."""
from fractions import Fraction

PARAMS = {'x': 2, 'y': 3, 'z': 5}
ANSWER = 1 / 900
VARIANTS = [{'x': 7}]


def solve(x=2, y=3, z=5):
    return 1 / (x * y * z) ** 2


def check(x=2, y=3, z=5):
    x, y, z = Fraction(x), Fraction(y), Fraction(z)
    s = x * y + y * z + x * z
    N = 1 / (x + y + z) * (1 / x + 1 / y + 1 / z) / s * (1 / (x * y) + 1 / (y * z) + 1 / (x * z))
    assert N not in (1 / x ** 2 + 1 / y ** 2 + 1 / z ** 2, 1 / (x * y * z), 1 / s)
    return float(N)
