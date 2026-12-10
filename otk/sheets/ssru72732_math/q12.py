"""ข้อ 3 (digest 12) — r = 1 − cos 2θ = 2 sin²θ; the shaded parts (the right half of the upper loop, θ ∈ [0, π/2], and the left half of
the lower loop, its mirror image) have area 2·½∫₀^{π/2}(1 − cos 2θ)²dθ = 2·(3π/8) = 3π/4.

The answer is the area. ``check`` takes the polygon (shoelace) area of the curve for θ ∈ [0, π/2] closed at the origin, twice.
"""

import math

PARAMS = {"a": 1.0}
ANSWER = 3 * math.pi / 4
VARIANTS = [{"a": 2.0}, {"a": 0.5}, {"a": 3.0}]
TOL = 1e-8


def solve(a=1.0):
    """r = a(1 − cos 2θ)."""
    return 2 * a * a * 3 * math.pi / 8


def check(a=1.0):
    n = 20000
    pts = [(0.0, 0.0)]
    for i in range(n + 1):
        t = math.pi / 2 * i / n
        r = a * (1 - math.cos(2 * t))
        pts.append((r * math.cos(t), r * math.sin(t)))
    area = 0.5 * abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1])))
    return 2 * area
