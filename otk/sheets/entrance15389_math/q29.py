"""ข้อ 29 — −2u · v = 2v · w with |u| = |w|, so the cosines are opposite: π − π/5.

``check`` turns w until the lengths are equal."""
from fractions import Fraction as F
from math import cos, hypot, pi, sin

PARAMS = {'t': F(1, 5)}                         # in units of π
ANSWER = F(4, 5)
VARIANTS = [{'t': F(1, 3)}, {'t': F(3, 4)}]


def solve(t=F(1, 5)):
    return 1 - t


def check(t=F(1, 5)):
    v = 0.7                                     # along the x-axis; |u| = |w| = 1
    goal = hypot(cos(t * pi) - v, sin(t * pi))
    lo, hi = 0.0, 1.0
    for _ in range(100):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if hypot(v + cos(m * pi), sin(m * pi)) > goal else (lo, m)
    return lo
