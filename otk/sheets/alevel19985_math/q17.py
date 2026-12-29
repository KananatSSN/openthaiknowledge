"""ข้อ 17 — The foci are 10 apart on y = −2 and A(3, −5) is 3 below that line, so the area is 15.

``check`` uses the coordinates of the foci."""
import math

PARAMS = {'a2': 16, 'b2': 9, 'A': (3, -5)}
ANSWER = 15
VARIANTS = [{'A': (4, 2)}, {'a2': 144, 'b2': 25}, {'a2': 9, 'A': (0, 4)}]


def solve(a2=16, b2=9, A=(3, -5)):
    return math.sqrt(a2 + b2) * abs(A[1] + 2)


def check(a2=16, b2=9, A=(3, -5)):
    c = math.sqrt(a2 + b2)
    F1, F2 = (-1 - c, -2), (-1 + c, -2)
    # both foci give the same difference of distances at a vertex
    V = (-1 + math.sqrt(a2), -2)
    assert abs(math.dist(V, F1) - math.dist(V, F2) - 2 * math.sqrt(a2)) < 1e-9
    a, b, d = math.dist(A, F1), math.dist(A, F2), 2 * c
    s = (a + b + d) / 2
    return math.sqrt(s * (s - a) * (s - b) * (s - d))
