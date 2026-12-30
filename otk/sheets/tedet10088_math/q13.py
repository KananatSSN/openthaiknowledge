"""ข้อ 13 — The numerator is −(x − y)(y − z)(z − x). The answer is the option number.

``check`` puts in numbers; s is the sign of the denominator."""
from fractions import Fraction

PARAMS = {'s': 1}
ANSWER = 2
VARIANTS = [{'s': -1}]


def solve(s=1):
    return (-2, -1, 1, 2, 3).index(-s) + 1


def check(s=1):
    vals = {Fraction(x * x * (y - z) + y * y * (z - x) + z * z * (x - y), s * (x - y) * (y - z) * (z - x)) for x, y, z in ((1, 2, 4), (0, 5, 7), (3, -2, 8))}
    return (-2, -1, 1, 2, 3).index(vals.pop()) + 1 if len(vals) == 1 else None

