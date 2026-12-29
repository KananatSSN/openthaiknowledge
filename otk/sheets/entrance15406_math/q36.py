"""ข้อ 36 — y² = 4x has the focus S(1, 0) and the directrix x = −1. PS = 2 is also the distance from S to the directrix.
PS is the line x = 1, which does not meet the Y axis, and QS is not vertical.

``check`` tests the statements by distances."""
from fractions import Fraction as F
from math import hypot

PARAMS = {'side': 1}                            # the directrix x = side in statement 1
ANSWER = '3'
VARIANTS = [{'side': -1}]


def solve(side=1):
    return '3' if side == 1 else '1, 3'


def check(side=1):
    P, Q = (1, 2), (F(1, 4), 1)
    pts = [(y * y / 4, y) for y in (-3, -1, 0, 2, 5)]
    f = next(k / 8 for k in range(1, 81) if all(abs(hypot(x - k / 8, y) - x - k / 8) < 1e-9 for x, y in pts))      # the directrix is x = −f
    S = (f, 0)
    one = side == -f
    two = all((-x, y) in pts for x, y in pts)
    three = hypot(P[0] - S[0], P[1] - S[1]) == 2 * f
    four = P[0] != S[0]
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four, Q[0] == S[0]), 1) if v)
