"""ข้อ 27 — The angles at A and at the line beyond B add up to 45°.

``check`` uses the cosine rule; n is the 3 squares in a row."""
from cmath import phase
from math import acos, degrees, sqrt

PARAMS = {'n': 3}
ANSWER = 135
TOL = 1e-06
VARIANTS = [{'n': 4}]


def solve(n=3):
    A, B, C = 0, 1, complex(n, 1)
    ABC = abs(phase((A - B) / (C - B)))
    CAB = abs(phase((C - A) / (B - A)))
    return round(degrees(ABC - CAB), 6)


def check(n=3):
    a2, b2 = (n - 1) ** 2 + 1, n * n + 1         # the squares of BC and AC, with AB = 1
    ABC = acos((a2 + 1 - b2) / (2 * sqrt(a2)))
    CAB = acos((b2 + 1 - a2) / (2 * sqrt(b2)))
    return round(degrees(ABC - CAB), 6)

