"""ข้อ 26 — a² = b² + c² − bc gives A = 60°, and tan B = b sin 60°/(c − b cos 60°) = (√3/2)/√3 = ½.

``ratio`` is c/b. ``check`` works out a and uses the law of cosines."""
import math
from fractions import Fraction

PARAMS = {'ratio': 0.5 + math.sqrt(3)}
ANSWER = Fraction(1, 2)
VARIANTS = [{'ratio': 1}, {'ratio': 2}, {'ratio': 3.5}]


def solve(ratio):
    return math.sqrt(3) / 2 / (ratio - 0.5)


def check(ratio):
    b, c = 1.0, ratio
    a = math.sqrt(b * b + c * c - b * c)
    return math.tan(math.acos((a * a + c * c - b * b) / (2 * a * c)))
