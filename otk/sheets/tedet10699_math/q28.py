"""ข้อ 28 — A turns 120 + 30 + 30 + 120 + 120 + 30 = 450 degrees.

``check`` rolls the triangle with coordinates; s is the side 4."""
from fractions import Fraction
from cmath import phase, pi, rect
from math import degrees

PARAMS = {'s': 4}
ANSWER = 30
TOL = 1e-06
VARIANTS = [{'s': 8}]


def solve(s=4):
    turns = 0
    pivot = 1                                    # A = 0, B = 1, C = 2
    for step in range(8):
        if pivot != 0:
            turns += 30 if step % 2 else 120     # every second pivot is in a corner
        pivot = (pivot + 1) % 3
    return Fraction(turns, 360) * 2 * 3 * s


def check(s=4):
    corners = [0, 2 * s, 2 * s + 2j * s, 2j * s]
    wall = []
    for k in range(4):
        a, b = corners[k], corners[(k + 1) % 4]
        wall += [a, (a + b) / 2]
    P = [complex(0), complex(s), s * rect(1, pi / 3)]
    total, pivot = 0.0, 1
    for k in range(8):
        z = P[pivot]
        nxt = (pivot + 1) % 3
        goal = wall[(k + 2) % 8]
        angle = -phase((goal - z) / (P[nxt] - z))
        total += abs(P[0] - z) * degrees(angle) / 360 * 2 * 3
        P = [z + (p - z) * rect(1, -angle) for p in P]
        pivot = nxt
    back = abs(P[2]) < 1e-6 and abs(P[0] - s) < 1e-6
    return round(total, 6) if back else None

