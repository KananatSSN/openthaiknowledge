"""ข้อ 23 — |iz + 5 − 3i| = |z − (3 + 5i)|, at most |3 + 5i − i| + 2 = 7.

``check`` walks round the circle; r is the radius."""
from math import cos, pi, sin

PARAMS = {'r': 2}
ANSWER = 7
VARIANTS = [{'r': 4}]
TOL = 1e-5


def solve(r=2):
    return 5 + r


def check(r=2):
    best = 0
    for k in range(20000):
        t = 2 * pi * k / 20000
        z = complex(r * cos(t), 1 + r * sin(t))
        best = max(best, abs(1j * z + 5 - 3j))
    return best
