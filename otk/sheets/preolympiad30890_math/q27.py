"""ข้อ 27 — x − 6 − 9x ≤ 9x gives x ≥ −6/17, so both −0.75 and −0.5 fail: two options fit.

(1/3)(x − c) − 3x ≤ 3x; the answer lists the options that fail. ``check`` substitutes."""
from fractions import Fraction

PARAMS = {'c': 6}
ANSWER = (Fraction(-3, 4), Fraction(-1, 2))
VARIANTS = [{'c': 10}, {'c': -6}, {'c': 1}]
OPTIONS = (Fraction(-3, 4), Fraction(-1, 2), Fraction(1, 4), Fraction(3, 4))


def solve(c=6):
    return tuple(x for x in OPTIONS if x < Fraction(-c, 17))


def check(c=6):
    return tuple(x for x in OPTIONS if (x - c) / 3 - 3 * x > 3 * x)
