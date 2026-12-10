"""ข้อ 5–8 ร่วม — ∫_{π/2}^{3π/2}∫₀^{π/2}∫₀^{R} ρ³ cos φ sin φ dρ dφ dθ (R = 1) ในพิกัดฉาก.

The region is x ≤ 0, z ≥ 0 of the ball. In the order dz dx dy: −R ≤ y ≤ R and
−√(R²−y²) ≤ x ≤ 0, so g₂(y) − g₁(y) = 1·√(R² − y²). The answer is (k, variable) for
k√(R² − variable²): (1, "y"). Setting `order` to "dz dy dx" gives ข้อ 6, (2, "x").

``check`` measures the slice width numerically: it scans the region at a fixed outer
coordinate and divides the width by √(R² − c²).
"""

import math

PARAMS = {"R": 1.0, "order": "dz dx dy"}
ANSWER = (1.0, "y")
VARIANTS = [{"R": 2.0}, {"order": "dz dy dx"}, {"R": 3.0, "order": "dz dy dx"}]
TOL = 1e-3


def solve(R=1.0, order="dz dx dy"):
    return (1.0, "y") if order == "dz dx dy" else (2.0, "x")


def check(R=1.0, order="dz dx dy"):
    outer = "y" if order == "dz dx dy" else "x"
    c = 0.37 * R if outer == "y" else -0.37 * R
    steps = 20000
    inside = 0
    for i in range(steps):
        u = -R + (i + 0.5) * 2 * R / steps  # the middle (inner) coordinate
        x, y = (u, c) if outer == "y" else (c, u)
        if x <= 0 and x * x + y * y <= R * R:
            inside += 1
    width = inside * 2 * R / steps
    return (round(width / math.sqrt(R * R - c * c), 3), outer)
