"""ข้อ 98 — a² + b² = 25/4 and a²/9 + b²/4 = 1 give a² = 81/20, b² = 11/5: ab = 9√11/10.

``check`` bisects along the ellipse; d2 is the squared distance."""
from math import cos, pi, sin, sqrt

PARAMS = {'d2': 25 / 4}
ANSWER = 9 * 11 ** 0.5 / 10
VARIANTS = [{'d2': 5}]


def solve(d2=25 / 4):
    a2 = 9 * (d2 - 4) / 5
    return sqrt(a2 * (d2 - a2))


def check(d2=25 / 4):
    lo, hi = 0.0, pi / 2
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if 9 * cos(t) ** 2 + 4 * sin(t) ** 2 > d2 else (lo, t)
    return 6 * cos(lo) * sin(lo)
