"""ข้อ 7.1 (digest 22) — the triangle A(1, 2, 3), B(2, 1, 3), C(3, 1, 2) (the third vertex is printed "B"): AB × AC = ⟨1, 1, 1⟩, area √3/2.

The answer is the area. ``check`` uses Heron's formula on the side lengths.
"""

import math

PARAMS = {"C": (3.0, 1.0, 2.0)}
A, B = (1.0, 2.0, 3.0), (2.0, 1.0, 3.0)
ANSWER = math.sqrt(3) / 2
VARIANTS = [{"C": (0.0, 0.0, 0.0)}, {"C": (5.0, 5.0, 1.0)}, {"C": (1.0, 2.0, 7.0)}]
TOL = 1e-9
NOTE = "The third vertex is printed as B(3, 1, 2); read as C."


def solve(C=(3.0, 1.0, 2.0)):
    u = [b - a for a, b in zip(A, B)]
    v = [c - a for a, c in zip(A, C)]
    cross = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    return math.hypot(*cross) / 2


def check(C=(3.0, 1.0, 2.0)):
    a, b, c = math.dist(B, C), math.dist(A, C), math.dist(A, B)
    s = (a + b + c) / 2
    return math.sqrt(max(s * (s - a) * (s - b) * (s - c), 0.0))
