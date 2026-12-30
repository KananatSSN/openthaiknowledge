"""ข้อ 12 — The triangles ABF and BCG are congruent: BF = 8 and BG = 6.

``check`` computes the feet of the perpendiculars; s and g are the 10 and the BG = 6."""
from math import isqrt, sqrt

PARAMS = {'s': 10, 'g': 6}
ANSWER = 2
VARIANTS = [{'s': 15, 'g': 9}]


def solve(s=10, g=6):
    return abs(isqrt(s * s - g * g) - g)


def check(s=10, g=6):
    u = complex(g / s, sqrt(s * s - g * g) / s)  # BE as seen from B, with BC along the real axis
    foot = [(p * u.conjugate()).real for p in (s * 1j, s)]
    return round(abs(foot[0] - foot[1]), 9)

