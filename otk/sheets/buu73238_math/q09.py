"""ข้อ 9 — r(t) = ⟨cos 2t, 2t, sin 2t⟩ from (1, 0, 0) (t = 0) to (−1, π, 0) (t = π/2): |r′| = √8, length √8·π/2 = √2π.

The answer is √2π. ``check`` finds the end parameter from y = 2t and sums chords of the helix.
"""

import math

PARAMS = {"y_end": math.pi}
ANSWER = math.sqrt(2) * math.pi
VARIANTS = [{"y_end": 2 * math.pi}, {"y_end": 1.0}, {"y_end": 5.0}]
TOL = 1e-8


def solve(y_end=math.pi):
    return math.sqrt(8) * y_end / 2


def check(y_end=math.pi):
    T = y_end / 2
    n = 100000
    pts = [(math.cos(2 * t), 2 * t, math.sin(2 * t)) for t in (T * i / n for i in range(n + 1))]
    return sum(math.dist(p, q) for p, q in zip(pts, pts[1:]))
