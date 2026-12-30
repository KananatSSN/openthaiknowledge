"""ข้อ 10 — 2A = (A + B) + (A − B) with tangents 3/4 and 5/12: (7/6)/(11/16) = 56/33.

``check`` finds A from the arc functions; c is cos(A + B)."""
from math import acos, asin, sqrt, tan

PARAMS = {'c': 4 / 5}
ANSWER = 56 / 33
VARIANTS = [{'c': 12 / 13}]


def solve(c=4 / 5):
    p, q = sqrt(1 - c * c) / c, 5 / 12
    return (p + q) / (1 - p * q)


def check(c=4 / 5):
    A = (acos(c) + asin(5 / 13)) / 2
    return tan(2 * A)
