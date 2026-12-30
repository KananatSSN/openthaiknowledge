"""ข้อ 25 — a + b = 180 − C and c + d = C + 180 − 30.

``check`` measures in figures of several shapes; f is the 30°."""
from cmath import phase
from math import degrees

PARAMS = {'f': 30}
ANSWER = 330
VARIANTS = [{'f': 40}]


def solve(f=30):
    return 360 - f


def check(f=30):
    def ang(p, v, r):
        return abs(degrees(phase((p - v) / (r - v))))
    out = set()
    for A, G, s in ((-1 + 2j, 1.0, 0.4), (-1.5 + 2j, 0.9, 0.3), (-1 + 1.5j, 1.2, 0.5)):
        C, B = 0j, -1 + 0j
        D = -A * s                               # on the line AC below l
        F = -A * (s + 1)
        toward = (D - G) / abs(D - G)            # E lies on GD beyond D with the angle f at F
        lo, hi = 0.0, 50.0
        for _ in range(100):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if ang(D, F, D + m * toward) < f else (lo, m)
        E = D + lo * toward
        out.add(round(ang(B, A, C) + ang(A, B, C) + ang(G + 1, G, D) + ang(D, E, F), 5))
    return out.pop() if len(out) == 1 else None

