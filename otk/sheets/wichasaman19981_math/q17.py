"""ข้อ 17 — AB = (1, −4, −2), CD = (x − 2, 4, −2): x − 14 = 0, so AD = (14, 2, −1) and |AD| = √201.

D is (x, dy, dz). ``check`` finds x by linear interpolation of the dot product."""
import math

PARAMS = {'A': (0, 3, 2), 'B': (1, -1, 0), 'C': (2, 1, 3), 'dy': 5, 'dz': 1}
ANSWER = math.sqrt(201)
VARIANTS = [{'dy': 2}, {'B': (2, 0, 1)}, {'C': (1, 1, 1), 'dz': 4}]


def solve(A=(0, 3, 2), B=(1, -1, 0), C=(2, 1, 3), dy=5, dz=1):
    u = [b - a for a, b in zip(A, B)]
    x = C[0] - (u[1] * (dy - C[1]) + u[2] * (dz - C[2])) / u[0]
    return math.sqrt((x - A[0]) ** 2 + (dy - A[1]) ** 2 + (dz - A[2]) ** 2)


def check(A=(0, 3, 2), B=(1, -1, 0), C=(2, 1, 3), dy=5, dz=1):
    def dot(x):
        return sum((b - a) * (d - c) for a, b, c, d in zip(A, B, C, (x, dy, dz)))

    x = -dot(0) / (dot(1) - dot(0))
    return math.dist(A, (x, dy, dz))
