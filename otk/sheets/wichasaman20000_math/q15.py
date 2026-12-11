"""ข้อ 15 — ab = 2 · 24 = 48 and a² + b² = 100, so (a + b)² = 196 and sin A + sin B = (a + b)/c = 14/10 = 7/5.

The answer is sin A + sin B. ``check`` solves for the legs and takes the sines from the angles."""

import math
from fractions import Fraction

PARAMS = {'c': 10, 'area': 24}
ANSWER = Fraction(7, 5)
VARIANTS = [{'area': 20}, {'c': 13, 'area': 30}, {'c': 5, 'area': 6}]


def solve(c=10, area=24):
    s = c * c + 4 * area
    return math.sqrt(s) / c


def check(c=10, area=24):
    # a, b are the roots of t² − (a + b)t + ab with a² + b² = c²: solve a by bisection on ab = 2·area
    lo, hi = 1e-9, c / math.sqrt(2)
    for _ in range(200):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if a * math.sqrt(c * c - a * a) < 2 * area else (lo, a)
    b = math.sqrt(c * c - a * a)
    A = math.atan2(a, b)
    return math.sin(A) + math.sin(math.pi / 2 - A)
