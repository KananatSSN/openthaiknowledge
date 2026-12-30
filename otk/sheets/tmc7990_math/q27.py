"""ข้อ 27 — r is least for equal legs, √2 − 1, and stays below 1/2, so (x + y)/2 = (2√2 − 1)/4 = (√8 − 1)/4 and 64 + 1 + 16 = 81.

``check`` finds the bounds on a net of triangles and searches A, B, C; k is the multiple asked for."""
from math import cos, pi, sin, sqrt

PARAMS = {'k': 1}
ANSWER = 81
VARIANTS = [{'k': 2}]


def solve(k=1):
    # k(√8 − 1)/4: for k = 2 it is (√8 − 1)/2
    return 64 + 1 + (4 // k) ** 2


def check(k=1):
    r = [1 / (1 + cos(t) + sin(t)) for t in (j * pi / 4000 for j in range(1, 2000))]
    x, y = min(r), round(max(r), 3)
    assert abs(x - (sqrt(2) - 1)) < 1e-9 and max(r) < y == 0.5
    v = k * (x + y) / 2
    return min(A * A + B * B + C * C for C in range(1, 12) for B in range(1, 12) for A in (round((v * C + B) ** 2),)
               if A > 0 and abs(sqrt(A) - B - v * C) < 1e-9)
