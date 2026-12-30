"""ข้อ 13 — 6 · sin 30° = 3.

``check`` turns the ladder as a complex number; n is the 6."""
from cmath import exp
from math import pi

PARAMS = {'n': 6}
ANSWER = 3
TOL = 1e-09
VARIANTS = [{'n': 8}]


def solve(n=6):
    return n / 2


def check(n=6):
    return n * abs(exp(1j * (pi / 2 - pi / 6)).real)

