"""ข้อ 28 — AC = CB = (−2, 2), whose product is 8; 8 along (−1, 1)/√2 is (−4√2, 4√2).

``check`` tests the size and direction of each option."""
from math import hypot, sqrt

PARAMS = {'flip': False}                        # A and B change places
ANSWER = '3'
VARIANTS = [{'flip': True}]


def solve(flip=False):
    return '4' if flip else '3'


def check(flip=False):
    A, B = ((-1, 3), (3, -1)) if flip else ((3, -1), (-1, 3))
    C = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
    dot = (C[0] - A[0]) * (B[0] - C[0]) + (C[1] - A[1]) * (B[1] - C[1])
    d = (B[0] - A[0], B[1] - A[1])
    r = 4 * sqrt(2)
    return ', '.join(str(i) for i, (x, y) in enumerate(((-4, 4), (4, -4), (-r, r), (r, -r)), 1)
                     if abs(hypot(x, y) - dot) < 1e-9 and abs(x * d[1] - y * d[0]) < 1e-9 and x * d[0] + y * d[1] > 0)
