"""ข้อ 26 — The lines cut the X axis at −20 and 62 and meet at height 40: the area is 82 · 40/2 = 1640.

``check`` turns a point of the line through 90° and uses the corners; k is the 100, the point (12, y) moving with it."""
from fractions import Fraction

PARAMS = {'k': 100}
ANSWER = 1640
VARIANTS = [{'k': 20}]


def solve(k=100):
    h = Fraction(60 + k, 4)
    # half of h · (4h/5 + 5h/4)
    return float(h * h * Fraction(41, 40))


def check(k=100):
    y = Fraction(60 + k, 4)
    x0 = Fraction(-k, 5)
    # vector from (12, y) to (x0, 0), turned clockwise: (u, v) → (v, −u)
    u, v = x0 - 12, -y
    p, q = v, -u
    t = -y / q
    x1 = 12 + t * p
    return float(abs(x1 - x0) * y / 2)
