"""ข้อ 20 — 100d − 20(70 − d) = 5440 gives 120d = 6840, d = 57 days.

The answer is the days worked. ``check`` tries every d."""

from fractions import Fraction

PARAMS = {'days': 70, 'pay': 100, 'fine': 20, 'got': 5440}
ANSWER = 57
VARIANTS = [{'got': 6400}, {'fine': 30, 'got': 5150}, {'days': 60, 'got': 4560}]


def solve(days=70, pay=100, fine=20, got=5440):
    v = Fraction(got + fine * days, pay + fine)
    return int(v) if v.denominator == 1 else None


def check(days=70, pay=100, fine=20, got=5440):
    return next((d for d in range(days + 1) if pay * d - fine * (days - d) == got), None)
