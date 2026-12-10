"""ข้อ 5 — two circles of radius 7 in a 28 × 14 rectangle; the diagonal through their touching point leaves half of the part outside the circles
below it: (392 − 98π)/2 = 196 − 49·22/7 = 42.

The answer is the area (π = 22/7). ``solve`` uses the half-turn symmetry; ``check`` integrates the circles' part below the diagonal column
by column and rescales π to 22/7.
"""

import math
from fractions import Fraction

PARAMS = {"r": 7}
ANSWER = 42
VARIANTS = [{"r": 14}, {"r": 21}, {"r": 35}]
TOL = 1e-4


def solve(r=7):
    v = (8 * r * r - 2 * Fraction(22, 7) * r * r) / 2
    return int(v) if v.denominator == 1 else float(v)


def check(r=7):
    W, H = 4 * r, 2 * r
    n = 200000
    dx = W / n
    circles_below = 0.0
    for i in range(n):
        x = (i + 0.5) * dx
        diag = H - H * x / W                      # from the top-left (0, H) to the bottom-right (W, 0)
        cx = r if x < 2 * r else 3 * r
        half = math.sqrt(max(r * r - (x - cx) ** 2, 0.0))
        lo, hi = r - half, r + half
        circles_below += max(0.0, min(hi, diag) - lo) * dx
    triangle = W * H / 2
    return triangle - circles_below / math.pi * 22 / 7
