"""ข้อ 21 — 3 cos α = 2 cos(60° − α) gives tan α = 2/√3, and AC/AB = (3/2)·sin β/sin α = (3/2)·(1/4) = 3/8.

``r`` is the 2/3 and ``total`` the 60° of α + β. ``check`` finds α by bisection and draws the triangle."""
import math
from fractions import Fraction

PARAMS = {'r': Fraction(2, 3), 'total': 60}
ANSWER = Fraction(3, 8)
VARIANTS = [{'r': Fraction(3, 4)}, {'total': 90}, {'r': Fraction(9, 10), 'total': 70}]


def solve(r, total):
    s, c = math.sin(math.radians(total)), math.cos(math.radians(total))
    tan = (1 / r - c) / s                                 # cos β = cos α·c + sin α·s
    return (s / tan - c) / r                              # sin β/sin α = s·cot α − c


def check(r, total):
    lo, hi = 1e-9, math.radians(total) - 1e-9
    for _ in range(200):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if math.cos(a) > r * math.cos(math.radians(total) - a) else (lo, a)
    b = math.radians(total) - lo
    # A = (0, 0) with AD along the X axis; B with AB = 1 above it, C below; BD/CD is the ratio of the heights
    height = math.sin(b)
    return height / float(r) / math.sin(lo)
