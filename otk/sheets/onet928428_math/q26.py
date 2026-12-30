"""ข้อ 26 — BC = 54 · cos 60° = 27.

``check`` halves an equilateral triangle; ab is the 54."""
from math import cos, radians

PARAMS = {'ab': 54}
ANSWER = 27
TOL = 1e-09
VARIANTS = [{'ab': 40}]


def solve(ab=54):
    return ab * cos(radians(60))


def check(ab=54):
    # ABC is half of an equilateral triangle with the side AB
    return ab / 2

