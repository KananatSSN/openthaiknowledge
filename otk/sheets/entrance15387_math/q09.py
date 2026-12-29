"""ข้อ 9 — ½(cos 2A − cos 3A) = ½(1/8 + 9/16).

``check`` evaluates the angles."""
from fractions import Fraction as F
from math import acos, sin

PARAMS = {'c': F(3, 4)}
ANSWER = F(11, 32)
VARIANTS = [{'c': F(1, 4)}, {'c': F(-1, 2)}]


def solve(c=F(3, 4)):
    return ((2 * c * c - 1) - (4 * c ** 3 - 3 * c)) / 2


def check(c=F(3, 4)):
    a = acos(c)
    return sin(a / 2) * sin(5 * a / 2)
