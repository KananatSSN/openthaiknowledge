"""ข้อ 8 — sin and tan grow and cos and cot fall from 0° to 90°; only sin 30° < sin 45° is true.

The answer lists the true options by number. ``check`` compares squares of the special values."""
import math
from fractions import Fraction

PARAMS = {'first': (30, 45), 'second': (30, 45), 'third': 45, 'fourth': 60}
ANSWER = '1'
VARIANTS = [{'third': 30}, {'second': (60, 45)}, {'fourth': 30, 'first': (60, 30)}]


def solve(first=(30, 45), second=(30, 45), third=45, fourth=60):
    options = (first[0] < first[1], second[0] > second[1], third < 45, fourth < 45)
    return ', '.join(str(i) for i, t in enumerate(options, 1) if t) or 'ไม่มี'


def check(first=(30, 45), second=(30, 45), third=45, fourth=60):
    sin2 = {30: Fraction(1, 4), 45: Fraction(1, 2), 60: Fraction(3, 4)}
    cos2 = {a: 1 - s for a, s in sin2.items()}
    options = (sin2[first[0]] < sin2[first[1]], cos2[second[0]] < cos2[second[1]],
               sin2[third] / cos2[third] < cos2[third] / sin2[third],
               math.tan(math.radians(fourth)) < 1 / math.tan(math.radians(fourth)) - 1e-9)
    return ', '.join(str(i) for i, t in enumerate(options, 1) if t) or 'ไม่มี'
