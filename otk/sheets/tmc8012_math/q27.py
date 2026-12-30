"""ข้อ 27 — With AB = 4 and BC = 1: tan GAP = 1/4 and tan PGA = 1/3 give tan(∠A + ∠G) = 7/11, so tan GPA = −7/11 and n − m = 18.

``check`` finds P and the angle with coordinates; w is AB."""
from fractions import Fraction

PARAMS = {'w': 4}
ANSWER = 18
VARIANTS = [{'w': 5}]


def solve(w=4):
    p, q = Fraction(1, w), Fraction(1, w - 1)
    t = -(p + q) / (1 - p * q)
    return t.denominator - t.numerator


def check(w=4):
    # AC: y = x/w; GD: y = 1 − x/(w − 1)
    x = 1 / (Fraction(1, w) + Fraction(1, w - 1))
    y = x / w
    g, a = (w - 1 - x, -y), (-x, -y)
    cross, dot = abs(g[0] * a[1] - g[1] * a[0]), g[0] * a[0] + g[1] * a[1]
    t = cross / dot
    assert t < 0
    return t.denominator - t.numerator
