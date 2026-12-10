"""ข้อ 8 — 65 km at 1 cm : 5 km is 13 cm on the plan (option 2).

The answer is the plan length. ``check`` steps along the plan."""

from fractions import Fraction

PARAMS = {'real': 65, 'per': 5}
ANSWER = 13
VARIANTS = [{'real': 90}, {'per': 13}, {'real': 120, 'per': 8}]


def solve(real=65, per=5):
    v = Fraction(real, per)
    return int(v) if v.denominator == 1 else float(v)


def check(real=65, per=5):
    cm = 0
    while cm * per < real:
        cm += 1
    return cm if cm * per == real else real / per
