"""ข้อ 5 — 2 kg and 7 marks of 100 g.

``check`` walks along the marks of the dial; t is the 7 marks after the 2."""
from fractions import Fraction

PARAMS = {'t': 7}
ANSWER = 27
VARIANTS = [{'t': 4}]


def solve(t=7):
    return 2 * 10 + t


def check(t=7):
    degrees = 2 * 36 + Fraction(36 * t, 10)      # the whole dial is 10 kg
    return next(k for k in range(100) if Fraction(360 * k, 100) == degrees)

