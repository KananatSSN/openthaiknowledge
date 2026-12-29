"""ข้อ 13 — The area is ½·4·6 = 12 and AC = 10, so the height from B is 24/10 = 2.4.

``check`` finds the nearest point of line AC to B."""
import math

PARAMS = {'A': (7, 6), 'B': (1, 2), 'C': (1, -2)}
ANSWER = 2.4
VARIANTS = [{'B': (0, 5)}, {'A': (4, 2)}, {'C': (-2, -6)}]


def solve(A=(7, 6), B=(1, 2), C=(1, -2)):
    cross = (B[0] - A[0]) * (C[1] - A[1]) - (B[1] - A[1]) * (C[0] - A[0])
    return abs(cross) / math.dist(A, C)


def check(A=(7, 6), B=(1, 2), C=(1, -2)):
    ux, uy = C[0] - A[0], C[1] - A[1]
    t = ((B[0] - A[0]) * ux + (B[1] - A[1]) * uy) / (ux * ux + uy * uy)
    return math.dist(B, (A[0] + t * ux, A[1] + t * uy))
