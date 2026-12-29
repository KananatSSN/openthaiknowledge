"""ข้อ 19 — cos θ = 0.835 and tan θ = 0.659; the others are more than 1.

``check`` compares squares as fractions."""
from fractions import Fraction as F
from math import asin, cos, sin, tan

PARAMS = {'s': 0.55}
ANSWER = '4'
VARIANTS = [{'s': 0.7}]


def solve(s=0.55):
    t = asin(s)
    v = (cos(t), 1 / cos(t), 1 / sin(t), tan(t), 1 / tan(t))
    return str(v.index(min(v)) + 1)


def check(s=0.55):
    q = F(round(s * 100), 100) ** 2
    v = (1 - q, 1 / (1 - q), 1 / q, q / (1 - q), (1 - q) / q)
    return str(v.index(min(v)) + 1)
