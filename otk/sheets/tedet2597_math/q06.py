"""ข้อ 6 — ∠ABD = 72° and the rest is 180° − ∠BDC = 144°.

``check`` measures for several places of M; n is the number of points on the circle (A and D stay two steps apart over E)."""
from cmath import phase, rect
from math import degrees, pi

PARAMS = {'n': 5}
ANSWER = 216
VARIANTS = [{'n': 6}]


def solve(n=5):
    step = 180 / n                           # the angle over one arc
    return round(2 * step + 180 - step, 9)


def check(n=5):
    p = {k: rect(1, 2 * pi * i / n) for i, k in enumerate('DEA')}
    p['C'], p['B'] = rect(1, -2 * pi / n), rect(1, -4 * pi / n)

    def angle(a, v, b):
        return degrees(abs(phase((a - v) / (b - v))))
    out = set()
    for t in (0.2, 0.5, 0.8):
        M = p['B'] + t * (p['A'] - p['B'])
        A, B, C, D = (p[k] for k in 'ABCD')
        out.add(round(angle(A, B, D) + angle(M, C, D) + angle(D, M, C) + angle(B, D, M), 6))
    return out.pop() if len(out) == 1 else None

