"""ข้อ 30 — Reflect P in both radii: the images are 60° apart, 10 from O.

``check`` searches the points on the radii; r is the 10."""
from cmath import rect
from math import radians

PARAMS = {'r': 10}
ANSWER = 10
TOL = 1e-09
VARIANTS = [{'r': 8}]


def solve(r=10):
    return r


def check(r=10):
    best = 99.0
    n = 300
    for k in range(1, 30):
        P = rect(r, radians(k))
        # Q on the first radius, then the shortest way over the second one by reflecting P
        P2 = rect(r, radians(60 - k))
        best = min(best, min(abs(P - r * i / n) + abs(P2 - r * i / n) for i in range(1, n + 1)))
    return round(best, 3)
