"""ข้อ 3 — r = 2√5, so V = 20 · 4√3 π = 80√3 π. The answer is the pair (80, 3).

``check`` computes in floating point; s is the 5 below the root of the length."""
from math import pi, sqrt

PARAMS = {'s': 5}
ANSWER = (80, 3)
VARIANTS = [{'s': 7}]


def solve(s=5):
    return (2 * 2 * s * 4, 3)


def check(s=5):
    r = 4 * sqrt(s) * pi / (2 * pi)
    v = pi * r * r * 4 * sqrt(3)
    return (round(v / pi / sqrt(3), 9), 3)

