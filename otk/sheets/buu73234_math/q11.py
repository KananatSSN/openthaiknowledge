"""ข้อ 11 — r = e^{kθ} (k = 4), 0 ≤ θ ≤ π/4: ds = √(r² + r′²)dθ = √(1 + k²)e^{kθ}dθ, length √17(e^π − 1)/4.

The answer is √(1 + k²)(e^{kπ/4} − 1)/k. ``check`` sums chords of the spiral over a fine partition.
"""

import math

PARAMS = {"k": 4.0}
ANSWER = math.sqrt(17) * (math.exp(math.pi) - 1) / 4
VARIANTS = [{"k": 1.0}, {"k": 2.0}, {"k": 0.5}]
TOL = 1e-7


def solve(k=4.0):
    return math.sqrt(1 + k * k) * (math.exp(k * math.pi / 4) - 1) / k


def check(k=4.0):
    n = 200000
    pts = [(math.exp(k * t) * math.cos(t), math.exp(k * t) * math.sin(t)) for t in (math.pi / 4 * i / n for i in range(n + 1))]
    return sum(math.dist(p, q) for p, q in zip(pts, pts[1:]))
