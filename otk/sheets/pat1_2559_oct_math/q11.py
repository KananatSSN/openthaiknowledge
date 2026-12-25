"""ข้อ 11 — θ/2 is in the second quadrant: sin = 1/√5, cos = −2/√5. cos/sin² = −2√5 and
sin 5φ = 16s⁵ − 20s³ + 5s = 1.64/√5, so the value is −328.

``c`` is cos θ with π < θ < 2π. ``check`` evaluates at the angle."""
import math
from fractions import Fraction

PARAMS = {'c': Fraction(3, 5)}
ANSWER = -328
VARIANTS = [{'c': Fraction(-3, 5)}, {'c': Fraction(7, 25)}, {'c': Fraction(5, 13)}]


def solve(c):
    s2 = (1 - c) / 2
    # cot φ cosec φ sin 5φ = cos φ (16s⁴ − 20s² + 5)/s
    return -100 * math.sqrt((1 - s2) / s2) * (16 * s2 * s2 - 20 * s2 + 5)


def check(c):
    p = (2 * math.pi - math.acos(c)) / 2
    return 100 / math.tan(p) / math.sin(p) * math.sin(5 * p)
