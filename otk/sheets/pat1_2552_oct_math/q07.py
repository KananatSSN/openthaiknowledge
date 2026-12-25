"""ข้อ 7 — dividing by BC + AC: a² − ab + b² = 2 = AB², so C = 60° and cot C = 1/√3.

``m`` is the 1 in a² − m·ab + b² = AB², so cos C = m/2. ``check`` builds a triangle; for m = 1 it also tests the printed condition."""
import math
from fractions import Fraction

PARAMS = {'m': 1}
ANSWER = 1 / math.sqrt(3)
VARIANTS = [{'m': -1}, {'m': 0}, {'m': Fraction(6, 5)}]


def solve(m):
    return m / math.sqrt(4 - m * m)


def check(m):
    a = 0.9
    b = (m * a + math.sqrt(m * m * a * a - 4 * (a * a - 2))) / 2
    if m == 1:
        assert abs(a ** 3 + b ** 3 - 2 * a - 2 * b) < 1e-9
    C = math.acos((a * a + b * b - 2) / (2 * a * b))
    return math.cos(C) / math.sin(C)
