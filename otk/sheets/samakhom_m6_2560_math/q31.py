"""ข้อ 31 — the bracket is −2/((√(x + 1) + √x)(√x + √(x − 1))(√(x + 1) + √(x − 1))), so the limit is −2/8 = −0.25.

``h`` is the 1. ``check`` uses that form with a large x, and the printed form with a middle one."""
import math
from fractions import Fraction

PARAMS = {'h': 1}
ANSWER = Fraction(-1, 4)
VARIANTS = [{'h': 2}, {'h': 3}, {'h': Fraction(1, 2)}]


def solve(h):
    return Fraction(-h * h) / 4


def check(h):
    def value(x):
        a, b, c = math.sqrt(x + h), math.sqrt(x), math.sqrt(x - h)
        return -2 * h * h * x ** 1.5 / ((a + b) * (b + c) * (a + c))
    x = 1000.0
    plain = x ** 1.5 * (math.sqrt(x + h) + math.sqrt(x - h) - 2 * math.sqrt(x))
    assert abs(plain - value(x)) < 1e-6
    return float(value(1e9))
