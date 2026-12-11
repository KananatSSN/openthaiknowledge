"""ข้อ 14 — the figure has C on BD with A, E the top corners, so with height h: BC = h/tan 60° and CD = h/tan 30°; their
sum h(1/√3 + √3) = 4h/√3 = 20 gives h = 5√3 and the area 20 · 5√3 = 100√3.

The answer is the rectangle's area. ``check`` places the points and measures the angles at C to confirm."""

import math

PARAMS = {'L': 20, 'a1': 60, 'a2': 30}
ANSWER = 100 * math.sqrt(3)
VARIANTS = [{'L': 12}, {'a1': 45, 'a2': 45}, {'a1': 70, 'a2': 50}]


def solve(L=20, a1=60, a2=30):
    h = L / (1 / math.tan(math.radians(a1)) + 1 / math.tan(math.radians(a2)))
    return L * h


def check(L=20, a1=60, a2=30):
    # bisect on h until BC + CD = L
    lo, hi = 1e-9, 1e6
    for _ in range(300):
        h = (lo + hi) / 2
        bc, cd = h / math.tan(math.radians(a1)), h / math.tan(math.radians(a2))
        lo, hi = (h, hi) if bc + cd < L else (lo, h)
    C, A, E = (bc, 0), (0, h), (L, h)          # B = (0, 0), D = (L, 0)
    ang = lambda p, q: math.degrees(math.atan2(abs(q[1] - p[1]), abs(q[0] - p[0])))
    assert abs(ang(C, A) - a1) < 1e-6 and abs(ang(C, E) - a2) < 1e-6
    return L * h
