"""ข้อ 15 — −1 + 1/3 − (4c − 2) = 4/3 − 4c.

``check`` puts c = log 3 in the options."""
from fractions import Fraction as F
from math import log, log10

PARAMS = {'p': 1}                               # log₃ of the cube root of 3ᵖ
ANSWER = '1'
VARIANTS = [{'p': 5}]
_O = ((F(4, 3), -4), (F(4, 3), 4), (F(8, 3), -4), (F(8, 3), 4))


def solve(p=1):
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == (F(p, 3) + 1, -4))


def check(p=1):
    v = log(9) / log(1 / 9) + log(3 ** (p / 3)) / log(3) - log10(0.81)
    return ', '.join(str(i) for i, (a, b) in enumerate(_O, 1) if abs(a + b * log10(3) - v) < 1e-9)
