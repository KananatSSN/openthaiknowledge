"""ข้อ 44 — By symmetry about the lines through the centre, the combination is a rectangle 2·19 by 2·98: 7448.

``check`` integrates the signed vertical length of the ellipse."""
from math import cos, pi, sin, sqrt

PARAMS = {'h': 19}
ANSWER = 7448
VARIANTS = [{'h': 10}]
TOL = 1e-2


def solve(h=19):
    return 4 * h * 98


def check(h=19):
    a, b, k = sqrt(19 * 1998), sqrt(98 * 1998), 98

    def part(lo, hi, n=40000):
        # x = h + a·sin(t)
        total = 0
        for i in range(n):
            t = lo + (hi - lo) * (i + 0.5) / n
            total += 2 * min(k, b * cos(t)) * a * cos(t)
        return total * (hi - lo) / n
    # split where x = 0
    lo, hi = -pi / 2, 0.0
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if h + a * sin(t) < 0 else (lo, t)
    return part(lo, pi / 2) - part(-pi / 2, lo)
