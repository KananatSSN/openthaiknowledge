"""ข้อ 27 — 78 L = 78,000 cm³ over a 60 cm depth: a base of 1,300 cm².

The answer is the base area. ``check`` tries areas."""

from fractions import Fraction

PARAMS = {'litres': 78, 'h': 60}
ANSWER = 1300
VARIANTS = [{'litres': 84}, {'h': 40}, {'litres': 30, 'h': 25}]


def solve(litres=78, h=60):
    v = Fraction(litres * 1000, h)
    return int(v) if v.denominator == 1 else float(v)


def check(litres=78, h=60):
    return next(a for a in range(1, 10 ** 6) if a * h == litres * 1000)
