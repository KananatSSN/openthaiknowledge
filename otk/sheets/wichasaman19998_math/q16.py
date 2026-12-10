"""ข้อ 16 — the figure puts C at the end of the chord nearer A. With the centre at the origin, A = (−5, 0) and the
chord 3 units above AB (√(25 − 16) = 3), so C = (−4, 3) and tan CÂB = 3/(−4 + 5) = 3.

The answer is tan CÂB for radius r and chord length L. ``solve`` uses coordinates; ``check`` uses the
inscribed angle: CÂB = half the central angle CÔB."""

import math

PARAMS = {'r': 5, 'L': 8}
ANSWER = 3
VARIANTS = [{'L': 6}, {'r': 13, 'L': 10}, {'r': 2, 'L': 2}]


def solve(r=5, L=8):
    h = math.sqrt(r * r - (L / 2) ** 2)
    return h / (-L / 2 + r)


def check(r=5, L=8):
    h = math.sqrt(r * r - (L / 2) ** 2)
    angle_cob = math.atan2(h, -L / 2)                 # C = (−L/2, h), B = (r, 0)
    return math.tan(angle_cob / 2)
