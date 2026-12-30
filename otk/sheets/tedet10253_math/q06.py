"""ข้อ 6 — 29.20 m.

``check`` buys coil by coil; a is the side in centimetres."""
from fractions import Fraction
from math import ceil

PARAMS = {'a': 365}
ANSWER = 3
VARIANTS = [{'a': 385}]


def solve(a=365):
    return ceil(Fraction(8 * a, 1000))


def check(a=365):
    coils = 0
    while coils * 1000 < sum(a for _ in range(8)):
        coils += 1
    return coils

