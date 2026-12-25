"""ข้อ 32 — tan C (cot A + cot B) = c²/(ab cos C) = 2c²/(a² + b² − c²) = 2/30, and 3 times that is 0.2.

31 is ``k``. ``check`` measures the angles of one such triangle."""
import math
from fractions import Fraction

PARAMS = {'k': 31}
ANSWER = Fraction(1, 5)
VARIANTS = [{'k': 7}, {'k': 4}, {'k': 3}]


def solve(k):
    return Fraction(6, k - 1)


def check(k):
    a, b, c = math.sqrt(k / 2 + 0.2), math.sqrt(k / 2 - 0.2), 1.0
    angle = lambda p, q, r: math.acos((q * q + r * r - p * p) / (2 * q * r))
    return 3 * math.tan(angle(c, a, b)) * (1 / math.tan(angle(a, b, c)) + 1 / math.tan(angle(b, a, c)))
