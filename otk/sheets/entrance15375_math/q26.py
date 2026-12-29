"""ข้อ 26 — D = A + C − B = (2, 3) and BC is x − 3y − 7 = 0, so the distance is |2 − 9 − 7|/√10 = 7√10/5.

``check`` divides the area of the parallelogram by the length of BC."""
from math import hypot, sqrt

PARAMS = {'A': (-4, 1), 'B': (-5, -4), 'C': (1, -2)}
ANSWER = 7 * sqrt(10) / 5
VARIANTS = [{'A': (-4, 3)}, {'C': (3, 2)}]


def solve(A=(-4, 1), B=(-5, -4), C=(1, -2)):
    D = (A[0] + C[0] - B[0], A[1] + C[1] - B[1])
    a, b = C[1] - B[1], B[0] - C[0]
    return abs(a * D[0] + b * D[1] - a * B[0] - b * B[1]) / hypot(a, b)


def check(A=(-4, 1), B=(-5, -4), C=(1, -2)):
    D = (A[0] + C[0] - B[0], A[1] + C[1] - B[1])
    corners = [A, B, C, D]
    area = abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(corners, corners[1:] + corners[:1]))) / 2
    return area / hypot(C[0] - B[0], C[1] - B[1])
