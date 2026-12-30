"""ข้อ 6 — BD : DC = 1 : 2 and E is the middle of CA, so BCE = 1/2 and BDE = 1/2 − 1/3 = 1/6.

``check`` uses coordinates; first is the area of ABD."""
from fractions import Fraction

PARAMS = {'first': (1, 3)}
ANSWER = 1 / 6
TOL = 1e-12
VARIANTS = [{'first': (1, 4)}]


def solve(first=(1, 3)):
    s = first[0] / first[1]                                     # the other two parts are equal
    return s / 2


def check(first=(1, 3)):
    s = Fraction(*first)

    def area(a, b, c):
        return abs((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])) / 2
    a, b, c = (0, 2), (0, 0), (1, 0)
    d = (s, 0)
    rest = area(a, d, c)
    t = rest / 2 / rest                                         # CE as a part of CA
    e = (c[0] + (a[0] - c[0]) * t, c[1] + (a[1] - c[1]) * t)
    assert area(a, d, e) == area(c, d, e)
    return float(area(b, d, e))

