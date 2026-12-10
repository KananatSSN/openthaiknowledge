"""ข้อ 26 — four congruent faces with base 6 and slant height 8 give 4·(6·8/2) = 96 (option 2).

The answer is the lateral area for base side s and slant height h. ``check`` builds the pyramid in coordinates."""

from fractions import Fraction

PARAMS = {'s': 6, 'h': 8}
ANSWER = 96
VARIANTS = [{'h': 10}, {'s': 8}, {'s': 10, 'h': 13}]
TOL = 1e-9
NOTE = 'The pyramid is taken as regular with a square base, as the figure suggests; the transcript flags this as an assumption.'


def solve(s=6, h=8):
    v = Fraction(4 * s * h, 2)
    return int(v) if v.denominator == 1 else float(v)


def check(s=6, h=8):
    import math
    import numpy as np
    H = math.sqrt(h * h - (s / 2) ** 2)
    apex = np.array([0.0, 0.0, H])
    c = [np.array(p) for p in ((s / 2, s / 2, 0.0), (-s / 2, s / 2, 0.0), (-s / 2, -s / 2, 0.0), (s / 2, -s / 2, 0.0))]
    v = float(sum(np.linalg.norm(np.cross(c[i] - apex, c[(i + 1) % 4] - apex)) / 2 for i in range(4)))
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
