"""ข้อ 11 — A does 1/6 − 1/9 = 1/18 a day; after 2 days ⅔ remains: A alone takes 12 days, B 6, so a − b = 6.

The answer is a − b. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'both': 6, 'b': 9, 'days': 2}
ANSWER = 6
VARIANTS = [{'days': 3}, {'b': 10}, {'both': 4, 'b': 12}]
TOL = 1e-6


def solve(both=6, b=9, days=2):
    rb = Fraction(1, b)
    ra = Fraction(1, both) - rb
    left = 1 - days * Fraction(1, both)
    v = left / ra - left / rb
    return int(v) if v.denominator == 1 else float(v)


def check(both=6, b=9, days=2):
    ra = 1 / both - 1 / b
    left = 1 - days / both
    v = left / ra - left * b
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
