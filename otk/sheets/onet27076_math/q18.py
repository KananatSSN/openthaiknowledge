"""ข้อ 18 — 20 · 30/(20 + 30) = 12.

``check`` finds the crossing point of the two wires; h is the height of the wooden pole."""
from fractions import Fraction

PARAMS = {'h': 20}
ANSWER = 12
TOL = 1e-09
VARIANTS = [{'h': 60}]


def solve(h=20):
    return h * 30 / (h + 30)


def check(h=20):
    # from D: y = 30x/30, from A: y = h − hx/30
    x = Fraction(h) / (1 + Fraction(h, 30))
    assert x == h - Fraction(h, 30) * x
    return float(x)

