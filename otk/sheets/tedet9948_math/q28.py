"""ข้อ 28 — Opposite points give (2r)² each: 4 · 16.

``check`` measures the distances for several P; r is the radius 2."""
from cmath import pi, rect

PARAMS = {'r': 2}
ANSWER = 64
VARIANTS = [{'r': 3}]


def solve(r=2):
    return 4 * (2 * r) ** 2


def check(r=2):
    out = set()
    for t in (0.1, 0.25, 0.6):
        P = rect(r, t)
        out.add(round(sum(abs(P - rect(r, k * pi / 4)) ** 2 for k in range(8)), 9))
    return out.pop() if len(out) == 1 else None

