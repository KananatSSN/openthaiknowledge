"""ข้อ 8 — 80.2 cm = 802 mm (option 3).

The answer is the length in millimetres. ``check`` counts tenths of a centimetre."""

from fractions import Fraction

PARAMS = {'cm': 80.2}
ANSWER = 802
VARIANTS = [{'cm': 8.5}, {'cm': 125.5}, {'cm': 0.7}]


def solve(cm=80.2):
    v = Fraction(str(cm)) * 10
    return int(v) if v.denominator == 1 else float(v)


def check(cm=80.2):
    return round(cm * 10)
