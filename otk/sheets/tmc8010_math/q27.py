"""ข้อ 27 — PQ is 3/2 of the side s, and 5s + 2PQ = 1 gives s = 1/8, PQ = 3/16: 9 + 256 = 265.

``check`` cuts a pentagon with coordinates; total is the 1."""
from fractions import Fraction
from math import cos, hypot, pi, sin

PARAMS = {'total': 1}
ANSWER = 265
VARIANTS = [{'total': 2}]


def solve(total=1):
    pq = Fraction(3 * total, 16)
    return pq.numerator ** 2 + pq.denominator ** 2


def check(total=1):
    pts = [(sin(2 * pi * k / 5), cos(2 * pi * k / 5)) for k in range(5)]       # A on top, then B, C, D, E
    A, B, C, D, E = pts
    y = (A[1] + (C[1] + D[1]) / 2) / 2
    t = (y - B[1]) / (C[1] - B[1])
    assert 0 < t < 1 and abs(B[1] - E[1]) < 1e-12
    p = B[0] + t * (C[0] - B[0])
    side = hypot(A[0] - B[0], A[1] - B[1])
    pq = Fraction(2 * p / (5 * side + 4 * p) * total).limit_denominator(1000)
    assert abs(pq - 2 * p / (5 * side + 4 * p) * total) < 1e-9
    return pq.numerator ** 2 + pq.denominator ** 2
