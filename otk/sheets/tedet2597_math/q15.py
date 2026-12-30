"""ข้อ 15 — The constant is 9 − 17 = −8, with four pairs of factors.

``check`` tests the coefficients; r is the 17."""
from math import isqrt

PARAMS = {'r': 17}
ANSWER = 4
VARIANTS = [{'r': 21}]


def solve(r=17):
    c = 9 - r
    return sum(-c % d == 0 for d in range(1, -c + 1))


def check(r=17):
    c = 9 - r
    return sum(isqrt(b * b - 4 * c) ** 2 == b * b - 4 * c for b in range(-200, 201))

