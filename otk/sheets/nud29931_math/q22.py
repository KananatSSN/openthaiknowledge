"""ข้อ 22 — semicircles of diameter 8, 6, 4, 2 cm: π(4 + 3 + 2 + 1) = 10π ≈ 31.4 cm with π = 3.14 (option 3).

The answer is the length. ``check`` sums many short chords of each semicircle and rescales to π = 3.14.
"""

import math

PARAMS = {"step": 2.0, "n": 4, "pi": 3.14}
ANSWER = 31.4
VARIANTS = [{"n": 3}, {"step": 1.0}, {"n": 6, "step": 0.5}]
TOL = 1e-6


def solve(step=2.0, n=4, pi=3.14):
    return pi * sum(k * step / 2 for k in range(1, n + 1))


def check(step=2.0, n=4, pi=3.14):
    total = 0.0
    m = 20000
    for k in range(1, n + 1):
        r = k * step / 2
        pts = [(r * math.cos(math.pi * i / m), r * math.sin(math.pi * i / m)) for i in range(m + 1)]
        total += sum(math.dist(p, q) for p, q in zip(pts, pts[1:]))
    return total * pi / math.pi
