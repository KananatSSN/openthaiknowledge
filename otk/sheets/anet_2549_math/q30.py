"""ข้อ 30 — the mean is 6/0.12 = 50, so the coefficient of variation is 10/50 = 0.2.

``c``, ``md`` and ``sd`` are the 0.12, 6 and 10. ``check`` tries means in tenths."""
from fractions import Fraction

PARAMS = {'c': Fraction(3, 25), 'md': 6, 'sd': 10}
ANSWER = Fraction(1, 5)
VARIANTS = [{'sd': 8}, {'c': Fraction(1, 5)}, {'c': Fraction(1, 4), 'md': 3, 'sd': 4}]


def solve(c, md, sd):
    return sd * c / md


def check(c, md, sd):
    mean = next(Fraction(k, 10) for k in range(1, 10000) if md / Fraction(k, 10) == c)
    return sd / mean
