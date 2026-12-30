"""ข้อ 22 — 4ⁿ ≥ 512.

``check`` puts the films on one by one; m is the 512."""
from fractions import Fraction

PARAMS = {'m': 512}
ANSWER = 5
VARIANTS = [{'m': 100}]


def solve(m=512):
    return next(n for n in range(1, 100) if 4 ** n >= m)


def check(m=512):
    light, films = Fraction(1), 0
    while 1 - light < Fraction(m - 1, m):
        light -= Fraction(3, 4) * light
        films += 1
    return films

