"""ข้อ 3 — the tangents from (1, 0) touch where (3/4)(x − ¼) = ¼, x = 7/12 and y = ±√15/12; the third side is upright and touches at (−¼, 0).

The ellipse has the foci 0 and ``f`` = ½ and the long axis 1. The answer lists the points. ``check`` turns the line from A until it touches
and finds B on the circle."""
import math
from fractions import Fraction

PARAMS = {'f': 0.5}
ANSWER = ((Fraction(-1, 4), 0), (Fraction(7, 12), math.sqrt(15) / 12), (Fraction(7, 12), -math.sqrt(15) / 12))
TOL = 1e-5
VARIANTS = [{'f': 0.2}, {'f': 0.7}, {'f': -0.3}]


def solve(f):
    x = f / 2 + 1 / (4 * (1 - f / 2))
    y = math.sqrt((1 - f * f) / 4 * (1 - 4 * (x - f / 2) ** 2))
    return (f / 2 - 0.5, 0), (x, y), (x, -y)


def check(f):
    E = lambda x, y: math.hypot(x, y) + math.hypot(x - f, y) - 1       # negative inside

    def nearest(t):                                       # on the line from A = (1, 0) in the direction t
        at = lambda k: (1 + k * math.cos(t), k * math.sin(t))
        lo, hi = 0.0, 2.0
        for _ in range(100):
            a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
            lo, hi = (a, hi) if E(*at(a)) > E(*at(b)) else (lo, b)
        return E(*at(lo)), at(lo)
    lo, hi = math.pi / 2, math.pi
    for _ in range(80):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if nearest(t)[0] > 0 else (lo, t)
    x, y = nearest(lo)[1]
    side = -2 * math.cos(lo)                              # AB, with B on the circle
    left = 1 + side * math.cos(lo)
    assert abs(E(left, 0)) < 1e-6                         # the line through B and C touches at its middle
    return (left, 0), (x, y), (x, -y)
