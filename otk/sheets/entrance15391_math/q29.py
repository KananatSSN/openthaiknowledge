"""ข้อ 29 — u = AB + AD/2 and v = AB/2 + AD, so AB = (4/3)u − (2/3)v.

``check`` solves for the two numbers with coordinates."""
from fractions import Fraction as F

PARAMS = {'m': 2}                               # BM = BC/m and DN = DC/m
ANSWER = '4/3, -2/3'
VARIANTS = [{'m': 3}]


def solve(m=2):
    d = 1 - F(1, m * m)
    return f'{1 / d}, {-F(1, m) / d}'


def check(m=2):
    ab, ad = (F(3), F(4)), (F(-4), F(3))        # a tilted square
    u = [p + q / m for p, q in zip(ab, ad)]
    v = [p / m + q for p, q in zip(ab, ad)]
    d = u[0] * v[1] - u[1] * v[0]
    return f'{(ab[0] * v[1] - ab[1] * v[0]) / d}, {(u[0] * ab[1] - u[1] * ab[0]) / d}'
