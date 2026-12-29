"""ข้อ 8 — C = (3, 5); CA = (−4, −3) and CB = (5, 0) are both 5 long: ½·15 = 7.5.

``check`` uses Heron's formula and the equal radii."""
from math import hypot, sqrt

PARAMS = {'B': (8, 5)}
ANSWER = 7.5
VARIANTS = [{'B': (3, 0)}]


def solve(B=(8, 5)):
    k = 11 - 2 * 3
    px, py, qx, qy = -1 - 3, 2 - k, B[0] - 3, B[1] - k
    return abs(px * qy - py * qx) / 2


def check(B=(8, 5)):
    A, C = (-1, 2), (3, 5)
    a, b, c = hypot(B[0] - C[0], B[1] - C[1]), hypot(A[0] - C[0], A[1] - C[1]), hypot(A[0] - B[0], A[1] - B[1])
    assert a == b
    s = (a + b + c) / 2
    return sqrt(s * (s - a) * (s - b) * (s - c))
