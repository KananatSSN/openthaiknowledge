"""ข้อ 21 — 20% off 250 leaves 200 baht.

The answer is the price paid. ``check`` takes the discount first."""

from fractions import Fraction

PARAMS = {'tag': 250, 'off': 20}
ANSWER = 200
VARIANTS = [{'off': 15}, {'tag': 480}, {'tag': 1250, 'off': 12}]
TOL = 1e-9


def solve(tag=250, off=20):
    v = Fraction(tag * (100 - off), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(tag=250, off=20):
    return tag - tag * off / 100
