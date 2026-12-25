"""ข้อ 5 — z(|z| + 2) = −i, so z = −iy with y(y + 2) = 1: y = √2 − 1 and the imaginary part is 1 − √2.

2 is ``k``. ``check`` repeats z ← −i/(|z| + k)."""
import math
from fractions import Fraction

PARAMS = {'k': 2}
ANSWER = 1 - math.sqrt(2)
VARIANTS = [{'k': 1}, {'k': 3}, {'k': Fraction(3, 2)}]


def solve(k):
    return (k - math.sqrt(k * k + 4)) / 2


def check(k):
    z = 0j
    for _ in range(500):
        z = -1j / (abs(z) + float(k))
    assert abs(z * abs(z) + float(k) * z + 1j) < 1e-9
    return z.imag
