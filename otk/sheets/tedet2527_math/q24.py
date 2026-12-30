"""ข้อ 24 — 3 · 4 · 5 + 3 · 4².

``check`` adds the lateral area as a part of a circle; h is the shortest side 3."""
from math import isqrt, sqrt

PARAMS = {'h': 3}
ANSWER = 108
TOL = 1e-06
VARIANTS = [{'h': 0}]


def solve(h=3):
    slant = isqrt(h * h + 16)
    return 3 * 4 * slant + 3 * 16


def check(h=3):
    slant = sqrt(h * h + 4 * 4)
    round_base = 2 * 3 * 4
    part = round_base / (2 * 3 * slant)          # of the full circle with the radius slant
    return round(part * 3 * slant ** 2 + 3 * 4 * 4, 6)

