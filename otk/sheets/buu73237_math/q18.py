"""ข้อ 14 (digest 18) — r = a cos θ − b sin θ (a = 2, b = 1), 0 ≤ θ ≤ π: r² + r′² = a² + b² = 5, so the length is π√5 (one full
turn of the circle of diameter √5).

The answer is π√(a² + b²). ``check`` sums chords of the curve.
"""

import math

PARAMS = {"a": 2.0, "b": 1.0}
ANSWER = math.pi * math.sqrt(5)
VARIANTS = [{"a": 1.0}, {"b": 3.0}, {"a": 0.0, "b": 2.0}]
TOL = 1e-8


def solve(a=2.0, b=1.0):
    return math.pi * math.hypot(a, b)


def check(a=2.0, b=1.0):
    n = 200000
    pts = []
    for i in range(n + 1):
        t = math.pi * i / n
        r = a * math.cos(t) - b * math.sin(t)
        pts.append((r * math.cos(t), r * math.sin(t)))
    return sum(math.dist(p, q) for p, q in zip(pts, pts[1:]))
