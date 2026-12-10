"""ข้อ 9 — ∫_{−a}^{0}∫_{−√(a²−x²)}^{√(a²−x²)}∫_{√(x²+y²)}^{√(2a²−x²−y²)} … in cylindrical form (a = 3).

x ≤ 0 is π/2 ≤ θ ≤ 3π/2; the shadow is r ≤ a; z runs from the cone z = r to the sphere
z = √(2a² − r²). The answer is (θ₁, θ₂, r_max) = (π/2, 3π/2, 3).

``check`` samples the shadow's points, takes their angles in [−π/2, 3π/2) and largest
radius, rounding angles to multiples of π/4.
"""

import math

PARAMS = {"a": 3.0}
ANSWER = (math.pi / 2, 3 * math.pi / 2, 3.0)
VARIANTS = [{"a": 1.0}, {"a": 2.0}, {"a": 5.0}]
TOL = 1e-9


def solve(a=3.0):
    return (math.pi / 2, 3 * math.pi / 2, a)


def check(a=3.0):
    n, thetas, radii = 60, [], []
    for i in range(n + 1):
        x = -a + a * i / n
        half = math.sqrt(max(a * a - x * x, 0.0))
        for j in range(n + 1):
            y = -half + 2 * half * j / n
            if x < 0:
                t = math.atan2(y, x)
                thetas.append(t + 2 * math.pi if t < -math.pi / 2 else t)
            radii.append(math.hypot(x, y))
    snap = lambda v: round(v / (math.pi / 4)) * math.pi / 4  # noqa: E731
    return (snap(min(thetas)), snap(max(thetas)), max(radii))
