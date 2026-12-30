"""ข้อ 116 — The factors are cos(π/17), cos(2π/17), cos(4π/17), cos(8π/17): the product is sin(16π/17)/(16 sin(π/17)) = 1/16.

``check`` multiplies the sines; the variant leaves out the last factor sin(π/34)."""
from math import pi, sin

PARAMS = {'last': True}
ANSWER = 1 / 16
VARIANTS = [{'last': False}]


def solve(last=True):
    return 1 / 16 if last else sin(8 * pi / 17) / (8 * sin(pi / 17))


def check(last=True):
    value = sin(15 * pi / 34) * sin(13 * pi / 34) * sin(9 * pi / 34)
    return value * sin(pi / 34) if last else value
