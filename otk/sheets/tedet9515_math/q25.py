"""ข้อ 25 — 900 − 0.4p pieces are sold, so p = 1125. The answer is the option number.

``check`` compares the options; s is the 60 pieces."""
from fractions import Fraction

PARAMS = {'s': 60}
ANSWER = 2
VARIANTS = [{'s': 80}]


def solve(s=60):
    best = 1000 + Fraction(100 * 100, 2 * (100 - s))
    opts = (1050, 1125, 1250, 1425, 1750)
    return min(range(5), key=lambda k: abs(opts[k] - best)) + 1


def check(s=60):
    return max(range(5), key=lambda k: (p := (1050, 1125, 1250, 1425, 1750)[k]) * (100 - (p - 2000) * (100 - s) / 100)) + 1

