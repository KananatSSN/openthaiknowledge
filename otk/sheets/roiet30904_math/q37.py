"""ข้อ 37 — base 35, quarter arcs of radius 21 and 14 about A, and the 7 cm step between them: 35 + 33 + 22 + 7 = 97 cm (π = 22/7).

The answer is the perimeter. ``check`` sums short chords along each arc and rescales π."""

from fractions import Fraction

PARAMS = {'r1': 21, 'r2': 14}
ANSWER = 97.0
VARIANTS = [{'r1': 28}, {'r2': 7}, {'r1': 35, 'r2': 7}]
TOL = 1e-6


def solve(r1=21, r2=14):
    return float(r1 + r2 + Fraction(22, 7) * (r1 + r2) / 2 + (r1 - r2))


def check(r1=21, r2=14):
    import math
    n = 20000
    arc = 0.0
    for r in (r1, r2):
        pts = [(r * math.cos(math.pi / 2 * i / n), r * math.sin(math.pi / 2 * i / n)) for i in range(n + 1)]
        arc += sum(math.dist(p, q) for p, q in zip(pts, pts[1:]))
    return r1 + r2 + arc / math.pi * 22 / 7 + (r1 - r2)
