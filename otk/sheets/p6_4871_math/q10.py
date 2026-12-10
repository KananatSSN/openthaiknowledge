"""ข้อ 10 — side 48 ÷ 4 = 12 and height 10 give 120 cm² (option 1).

The answer is the area. The item asks for the way to compute it; the answer records the value of the keyed expression. ``check`` builds the rhombus and uses the shoelace formula."""

from fractions import Fraction

PARAMS = {'P': 48, 'h': 10}
ANSWER = 120
VARIANTS = [{'P': 60}, {'h': 8}, {'P': 20, 'h': 3}]
TOL = 1e-9


def solve(P=48, h=10):
    v = Fraction(P, 4) * h
    return int(v) if v.denominator == 1 else float(v)


def check(P=48, h=10):
    import math
    s = P / 4
    dx = math.sqrt(s * s - h * h)
    Q = [(0, 0), (s, 0), (s + dx, h), (dx, h)]
    return abs(sum(Q[i][0] * Q[(i + 1) % 4][1] - Q[(i + 1) % 4][0] * Q[i][1] for i in range(4))) / 2
