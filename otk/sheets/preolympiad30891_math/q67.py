"""ข้อ 67 — 2(y − 3)(y + 3)/((y + 1)(y + 7)) · 2(y + 1)/(y + 3) = 4(y − 3)/(y + 7).

The answer is the matching option at the sample y. ``check`` divides the fractions as printed."""
from fractions import Fraction

PARAMS = {'y': 2}
ANSWER = 'ค'
VARIANTS = [{'y': 10}, {'y': -5}, {'y': 4}]


def options(y):
    return {'ก': Fraction(y + 7, y - 3), 'ข': Fraction(y - 3, y + 7),
            'ค': Fraction(4 * (y - 3), y + 7), 'ง': Fraction(4 * (y - 3), y - 7)}


def solve(y=2):
    value = Fraction(2 * (y - 3) * (y + 3) * 2 * (y + 1), (y + 1) * (y + 7) * (y + 3))
    return ', '.join(k for k, v in options(y).items() if v == value)


def check(y=2):
    value = Fraction(2 * y * y - 18, y * y + 8 * y + 7) / Fraction(y + 3, 2 * (y + 1))
    return ', '.join(k for k, v in options(y).items() if v == value)
